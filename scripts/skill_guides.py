"""Generate human-oriented skill guides from canonical role contracts and examples."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUP_NAMES = {
    "coordination": "Coordination and application knowledge",
    "application-discovery": "Application discovery and architecture",
    "functional-quality": "Functional testing",
    "performance-engineering": "Performance engineering",
    "observability": "Observability",
    "risk-and-assurance": "Security, accessibility, resilience and data quality",
    "failure-and-change": "Root cause, fixes and publication",
}

def render(root=ROOT):
    roles = json.loads((root / "contracts/agent-roles.json").read_text())["roles"]
    groups = json.loads((root / "contracts/knowledge-domains.json").read_text())["groups"]
    catalog = {s["id"]: s for s in json.loads((root / "skill-definition.json").read_text())["skills"]}
    examples = json.loads((root / "docs/skill-guide-examples.json").read_text())
    if set(examples) != set(catalog):
        raise ValueError("Every skill needs exactly one documented example")
    by_skill = {r["skill"]: (name, r) for name, r in roles.items()}
    docs = {}
    index = ["# Skills and agents: choose the right specialist", "",
             "37 skills and 37 roles, organized into seven application-knowledge domains. A skill is a reusable instruction set; a role is a specialist using it. Neither is a standalone service. Use the selected specialist directly for a narrow task, or qa-architect / qa-orchestrate for coordinated work.", "",
             "Start with [setup](GETTING-STARTED.md), then inspect the [application knowledge graph](APPLICATION-KNOWLEDGE.md). Existing records are the inputs, not a mandatory questionnaire. Every guide has an example prompt, expected deliverable, handoff, decision boundary and proposed knowledge contribution. Examples are illustrative, not execution receipts.", ""]
    for group in groups:
        group_id = group["id"]
        index += [f"## {GROUP_NAMES[group_id]}", "", "| Skill guide | Agent role | Purpose |", "|---|---|---|"]
        for name in group["skills"]:
            role, brief = by_skill[name]
            meta, example = catalog[name], examples[name]
            base = Path(meta["path"]).parent
            references = sorted(p.name for p in (root / base / "references").glob("*.md"))
            index.append(f"| [{name}](../{base.as_posix()}/README.md) | `{role}` | {meta['description']} |")
            guide = [f"# {name}", "", meta["description"], "",
                     f"- **Agent role:** `{role}`", f"- **Domain:** {GROUP_NAMES[group_id]}", "",
                     "## When to use it", "", f"**Inputs to inspect:** {brief['inputs']}.",
                     "Use existing application records, repository files and permitted tool evidence first. Do not ask the user for facts already available.", "",
                     "## Example prompt", "", f"> Use {name}. {example['prompt']}", "",
                     "## How it works", "", example["workflow"], "",
                     "## Expected output and handoff", "", f"- **Deliverable:** {brief['deliverable']}",
                     f"- **Return to:** {brief['handoff']}",
                     "- Report actual source, environment, revision and evidence; explicitly identify gaps and unexecuted work.", "",
                     "## What it contributes to application knowledge", "", example["knowledge"],
                     "Return redacted node/claim proposals to qa-knowledge; use the existing application identity and scope. The graph does not replace native records or authorize future actions.", "",
                     "## Boundaries and verification", "", brief["decision_boundary"],
                     "The example is a suggested workflow, not a verified live invocation. Inspect the actual client capabilities and applicable approval boundaries. If a dependency is unavailable, report the blocker and continue safe independent work.", "",
                     "## Instructions and references", "", "- [Skill instructions](SKILL.md)",
                     *[f"- [{ref}](references/{ref})" for ref in references], "- [License](LICENSE)", ""]
            docs[base / "README.md"] = "\n".join(guide)
        index.append("")
    index += ["## What is verified", "", "See [repository verification](../verification.md) for executable tests, [workflow evidence](AGENT-COORDINATION.md) for the local fixture, and [JMeter MCP](JMETER-MCP.md) for exact native read-only qualification. Provider-specific guidance is not proof of a live vendor connection. Real AI behavior varies by host/model; neither file installation nor a deterministic checker proves agent adherence.", ""]
    docs[Path("docs/SKILLS.md")] = "\n".join(index)
    return docs

def sync(root=ROOT):
    for relative, content in render(root).items():
        (root / relative).write_text(content, encoding="utf-8")

if __name__ == "__main__":
    sync()
