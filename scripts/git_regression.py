#!/usr/bin/env python3
"""Read-only Git commit comparison against scoped application knowledge; never execute tests."""
import argparse
import json
import os
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path
from application_knowledge import scope, load, query, identifier
from functional_coverage import analyze

COMMIT=re.compile(r"(?:[a-f0-9]{40}|[a-f0-9]{64})\Z")
MAX_DIFF=2*1024*1024
MAX_CHANGES=1000

def git(repo,*args,allowed=(0,)):
    # A selected local worktree, no inherited Git path/config override or optional lock.
    env={k:v for k,v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_OPTIONAL_LOCKS="0",GIT_CONFIG_NOSYSTEM="1",GIT_CONFIG_GLOBAL=os.devnull,GIT_TERMINAL_PROMPT="0")
    p=subprocess.run(["git","--no-pager","-C",str(repo),"-c","core.fsmonitor=false",*args],
                     stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=25,env=env)
    if p.returncode not in allowed:raise ValueError("Git read failed for selected repository/commit")
    if len(p.stdout)>MAX_DIFF:raise ValueError("Git output exceeds configured bound")
    return p

def source_path(value):
    return isinstance(value,str) and 0<len(value)<=500 and "\\" not in value and ":" not in value and not any(ord(c)<32 or ord(c)==127 for c in value) and all(part not in ("",".","..") for part in value.split("/"))

def changes(repository,base,head):
    repo=Path(repository).resolve(strict=True)
    actual=Path(os.fsdecode(git(repo,"rev-parse","--show-toplevel").stdout.rstrip(b"\r\n"))).resolve()
    if actual!=repo:raise ValueError("Select the exact Git worktree root")
    for commit in (base,head):
        if not isinstance(commit,str) or not COMMIT.fullmatch(commit):raise ValueError("Use full hexadecimal Git commit IDs")
        resolved=git(repo,"rev-parse","--verify",commit+"^{commit}").stdout.decode("ascii").strip()
        if resolved!=commit:raise ValueError("Commit does not resolve exactly")
    if git(repo,"merge-base","--is-ancestor",base,head,allowed=(0,1)).returncode!=0:
        raise ValueError("Base commit is not an ancestor of head; choose an appropriate common baseline")
    raw=git(repo,"diff","--raw","--no-abbrev","-z","--no-ext-diff","--no-textconv","--find-renames=50%","-l1000",base,head,"--").stdout
    if not raw:return []
    if not raw.endswith(b"\0"):raise ValueError("Incomplete Git diff output")
    try:parts=raw[:-1].decode("utf-8").split("\0")
    except UnicodeDecodeError as exc:raise ValueError("Non-UTF-8 Git path; broad manual impact review required") from exc
    rows=[];i=0
    while i<len(parts):
        header=parts[i];i+=1
        match=re.fullmatch(r":([0-7]{6}) ([0-7]{6}) [a-f0-9]{40,64} [a-f0-9]{40,64} (.+)",header)
        if not match:raise ValueError("Malformed raw Git diff header")
        old_mode,new_mode,status=match.groups()
        if not re.fullmatch(r"(?:[AMDTUXB]|[RC][0-9]{1,3}|M[0-9]{1,3})",status):raise ValueError("Unsupported Git change status")
        count=2 if status[0] in "RC" else 1
        if i+count>len(parts):raise ValueError("Incomplete Git path record")
        paths=parts[i:i+count];i+=count
        if not all(source_path(p) for p in paths):raise ValueError("Unsafe or unsupported Git path; broad manual impact review required")
        rows.append({"status":status,"paths":paths,"old_mode":old_mode,"new_mode":new_mode})
        if len(rows)>MAX_CHANGES:raise ValueError("Too many changed paths; segment the review")
    return rows

def preview(repository,application_root,environment,base,head):
    root,app=scope(Path(application_root));identifier(environment)
    diff=changes(repository,base,head)
    g=load(root,app);view=query(root,g,environment=environment,revision=base)
    # A source-path claim is one exact, repo-relative path per source artifact/node.
    mappings=defaultdict(set);blocked=defaultdict(set)
    for c in view["claims"]:
        if c["predicate"]!="source-path" or not source_path(c.get("value")):continue
        target=mappings if c["state"] in ("observed","validated","user-confirmed") and c["evidence_status"]=="verified" and not c["conflicting_values"] else blocked
        target[c["value"]].add(c["subject"])
    rows=[];mapped=set();unmapped=[];review=[]
    for row in diff:
        kind=row["status"][0];paths=row["paths"]
        # Additions and rename destinations have no established baseline path mapping.
        old=(paths[:1] if kind in "RC" else paths) if kind!="A" else []
        nodes={n for path in old for n in mappings.get(path,set())}
        uncertain={n for path in paths for n in blocked.get(path,set())}
        missing=[path for path in old if not mappings.get(path)]
        if kind=="A":missing=paths
        if kind in "RC":missing+=paths[1:]
        if missing or uncertain:unmapped.extend(missing);review.append("Unmapped or stale source relationship")
        if kind!="M" or row["old_mode"]!=row["new_mode"] or row["old_mode"] not in ("100644","100755"):review.append("Added, deleted, renamed or structurally changed path")
        mapped.update(nodes)
        rows.append({**row,"mapped_baseline_nodes":sorted(nodes),"unmapped_paths":sorted(set(missing)),"uncertain_baseline_nodes":sorted(uncertain)})
    scoped=analyze(root,environment,base,changed=sorted(mapped))
    if scoped["graph_digest"]!=view["graph_digest"]:raise ValueError("Graph changed during analysis; re-preview")
    known_cases=[c["id"] for c in scoped["cases"]]
    targeted=scoped["regression_preview"]["case_ids"] if mapped else []
    # Check each mapped node individually. A second mapped but untested file
    # must not be hidden just because another changed file has a test.
    edges=defaultdict(set)
    for c in view["claims"]:
        if ("object" in c and c["predicate"] in ("covers","exercises","uses","calls","depends-on","requires","reads","writes","contains")
                and c["state"] in ("observed","validated","user-confirmed") and c["evidence_status"]=="verified" and not c["conflicting_values"]):
            edges[c["subject"]].add(c["object"])
    reachable=set(targeted);frontier=list(targeted)
    while frontier:
        for target in edges[frontier.pop()]-reachable:
            reachable.add(target);frontier.append(target)
    unlinked=mapped-reachable
    if unlinked:review.append("Mapped source has no verified relationship to a selected test")
    if diff and not targeted:review.append("No impacted test relationship established")
    if scoped["regression_preview"]["review_required"] or scoped["unscoped_requirement_ids"]:
        review.append("Incomplete, stale, disputed or unscoped baseline knowledge requires review")
    if not view["claims"]:review.append("No baseline knowledge for exact commit and environment")
    if not diff:review.append("No committed change; not permission to omit testing")
    broad=bool(review)
    selection=(scoped["regression_preview"]["case_ids"] if not mapped else targeted)
    candidate=sorted(set(known_cases),key=lambda x:(x not in targeted, targeted.index(x) if x in targeted else x)) if broad else selection
    case_rows={c["id"]:c for c in scoped["cases"]}
    return {"application_id":app,"environment":environment,"base_revision":base,"head_revision":head,
            "baseline_graph_digest":view["graph_digest"],"changed_files":rows,"mapped_baseline_nodes":sorted(mapped),
            "unmapped_paths":sorted(set(unmapped)),"mapped_nodes_without_case_link":sorted(unlinked),"targeted_case_ids":targeted,
            "candidate_case_ids":candidate,"selected_case_bindings":[{"case_id":cid,"automation":case_rows[cid]["automation"]["identity"],"manual":case_rows[cid]["manual"]["identity"]} for cid in candidate],
            "impacted_requirement_ids":sorted(r["id"] for r in scoped["requirements"] if r["id"] in scoped["regression_preview"]["impacted_nodes"]),
            "selection_mode":"broad-review" if broad else "targeted-review","review_reasons":sorted(set(review)),
            "baseline_requirement_summary":scoped["summary"],"head_evidence_status":"not-assessed",
            "limitations":["Only committed Git snapshot differences and exact baseline source relationships; working tree changes are excluded.",
                           "Baseline mappings may need revision at head. Selection is a review candidate, never authorization to execute or omit other tests.",
                           "Unmapped/stale/structural changes recommend broad review of all known cases plus missing coverage. No claim of complete regression safety.",
                           "No Git write, checkout, dependency install, network call or test execution."]}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--repository",type=Path,required=True)
    p.add_argument("--application-root",type=Path,required=True);p.add_argument("--environment",required=True)
    p.add_argument("--base",required=True);p.add_argument("--head",required=True)
    a=p.parse_args()
    try:
        print(json.dumps(preview(a.repository,a.application_root,a.environment,a.base,a.head),indent=2))
        return 0
    except (ValueError,OSError,TypeError,KeyError,subprocess.TimeoutExpired) as exc:
        print("Git regression preview rejected: "+str(exc),file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
