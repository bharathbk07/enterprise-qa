#!/usr/bin/env python3
"""Derive bounded draft API test recipes from explicitly reviewed local OpenAPI JSON."""
import argparse
import json
import re
import sys
from pathlib import Path
from application_discovery import read_selected, unique, ROUTE
from application_knowledge import scope, load, query, digest, fingerprint, identifier, label

METHODS=("GET","POST","PUT","PATCH","DELETE","HEAD","OPTIONS")
NAME=re.compile(r"[A-Za-z_][A-Za-z0-9_-]{0,63}\Z")
COMPLEX={"$ref","allOf","anyOf","oneOf","not","if","then","else","dependentSchemas","dependentRequired","contains","prefixItems"}
MAX_CASES=300
MAX_OPERATIONS=100

def ptr(*parts):return "/"+"/".join(str(x).replace("~","~0").replace("/","~1") for x in parts)

def integer_bound(v,limit):
    return type(v) is int and -limit<=v<=limit

def preview(root,environment,revision,contract,operations=()):
    root,app=scope(Path(root));identifier(environment);label(revision,128)
    data,sha=read_selected(root,contract)
    def reject(_):raise ValueError("Non-finite JSON")
    spec=json.loads(data,object_pairs_hook=unique,parse_constant=reject)
    if not isinstance(spec,dict) or not isinstance(spec.get("openapi"),str) or not re.fullmatch(r"3\.[01]\.\d+",spec["openapi"]) or not isinstance(spec.get("paths"),dict):
        raise ValueError("Use a reviewed OpenAPI 3.0/3.1 JSON contract")
    if len(operations)>MAX_OPERATIONS or len(operations)!=len(set(operations)):raise ValueError("Invalid operation selection")
    graph=load(root,app);g=query(root,graph,environment=environment,revision=revision)
    known={c.get("object") for c in g["claims"] if c["predicate"]=="contains" and c["state"] in ("observed","validated","user-confirmed") and c["evidence_status"]=="verified" and not c["conflicting_values"] and any(e["path"]==contract and e["sha256"]==sha for e in c["evidence"])}
    cases=[];gaps=[];seen=set();selected=set()
    def gap(op,why):
        row={"operation":op,"reason":why}
        if row not in gaps:gaps.append(row)
        if len(gaps)>MAX_CASES:raise ValueError("Too many unresolved constraints; select fewer operations")
    def add(op,method,route,location,field,category,mutation,declaration,conformance,pointer,codes):
        key=digest([app,method,route,location,field,category])[:32]
        if key in seen:raise ValueError("Duplicate candidate identity")
        seen.add(key)
        endpoint="endpoint-"+digest([app,"endpoint",["contract",method,route]])[:32]
        cases.append({"case_id":"schema-"+key,"operation":op,"endpoint_node":endpoint if endpoint in known else None,"layer":"api","category":category,"location":location,"field":field,
                 "mutation":mutation,"contract_constraint":declaration,"contract_conformance":conformance,"expected_runtime_outcome":"pending-review",
                 "declared_response_codes":codes,"expected_http_status":None,"execution_status":"not-executed","automation_status":"draft-only",
                 "effect_boundary":"review potentially mutating request and isolated data/cleanup" if method in ("POST","PUT","PATCH","DELETE") else "review actual target and safe request effects",
                 "source":{"path":contract,"sha256":sha,"json_pointer":pointer}})
        if len(cases)>MAX_CASES:raise ValueError("Too many draft cases; select fewer operations")
    def field_cases(op,method,route,location,name,schema,required,pointer,codes):
        if not isinstance(name,str) or not NAME.fullmatch(name) or not isinstance(schema,dict):
            gap(op,"Unsupported field name or schema; review selected declaration");return
        if schema.get("readOnly") is True:
            gap(op,"Read-only field excluded from request recipes");return
        def emit(category,mutation,rule,conformance):
            add(op,method,route,location,name,category,mutation,rule,conformance,pointer,codes)
        if required and location!="path":
            emit("required-omission",{"action":"omit-field"},"Field declared required","nonconformant")
        if COMPLEX & schema.keys():
            gap(op,"Composition or reference not resolved; no type or boundary inference");return
        typ=schema.get("type")
        if typ not in ("integer","string","boolean"):
            gap(op,"Unsupported or ambiguous scalar type; inspect manually");return
        # Missing/type/boundary recipes modify one reviewed valid baseline, never synthesize a full valid request.
        if location=="body":
            emit("type-mismatch",{"action":"replace","value_kind":"incompatible-json-type","json_type":"string" if typ in ("integer","boolean") else "integer"},"Declared JSON type "+typ,"nonconformant")
        elif typ in ("integer","boolean"):
            emit("invalid-wire-representation",{"action":"replace","value_kind":"nonparseable-scalar","declared_type":typ},"Declared parameter type "+typ,"candidate-nonconformant")
        restricted=bool({"enum","const","pattern","format","multipleOf","exclusiveMinimum","exclusiveMaximum"} & schema.keys())
        if restricted:gap(op,"Additional scalar constraints require manual review; no positive boundary guarantee or literal enum/example import")
        if typ=="integer":
            if "exclusiveMinimum" in schema or "exclusiveMaximum" in schema:
                gap(op,"Exclusive integer boundary semantics not interpreted; inspect exact OpenAPI version");return
            low,high=schema.get("minimum"),schema.get("maximum")
            if ("minimum" in schema and not integer_bound(low,10**9)) or ("maximum" in schema and not integer_bound(high,10**9)) or (low is not None and high is not None and low>high):
                gap(op,"Unsupported or contradictory integer bounds");return
            # Exclusive semantics differ by OpenAPI version; omit all positive boundaries when any extra constraint exists.
            if low is not None:
                emit("below-minimum",{"action":"replace","value_kind":"integer","value":low-1},"Inclusive minimum "+str(low),"nonconformant")
                if not restricted:emit("at-minimum",{"action":"replace","value_kind":"integer","value":low},"Inclusive minimum "+str(low),"boundary-conformant-subject-to-baseline")
            if high is not None:
                emit("above-maximum",{"action":"replace","value_kind":"integer","value":high+1},"Inclusive maximum "+str(high),"nonconformant")
                if not restricted and high!=low:emit("at-maximum",{"action":"replace","value_kind":"integer","value":high},"Inclusive maximum "+str(high),"boundary-conformant-subject-to-baseline")
        if typ=="string":
            low,high=schema.get("minLength"),schema.get("maxLength")
            if ("minLength" in schema and (not integer_bound(low,4096) or low<0)) or ("maxLength" in schema and (not integer_bound(high,4096) or high<0)) or (low is not None and high is not None and low>high):
                gap(op,"Unsupported or contradictory string length bounds");return
            if low is not None:
                if low>0:emit("below-min-length",{"action":"replace","value_kind":"synthetic-string-length","length":low-1},"Minimum length "+str(low),"nonconformant")
                if not restricted:emit("at-min-length",{"action":"replace","value_kind":"synthetic-string-length","length":low},"Minimum length "+str(low),"boundary-conformant-subject-to-baseline")
            if high is not None:
                emit("above-max-length",{"action":"replace","value_kind":"synthetic-string-length","length":high+1},"Maximum length "+str(high),"nonconformant")
                if not restricted and high!=low:emit("at-max-length",{"action":"replace","value_kind":"synthetic-string-length","length":high},"Maximum length "+str(high),"boundary-conformant-subject-to-baseline")
    def params(op,values,origin):
        if not isinstance(values,list):raise ValueError("Malformed parameter list")
        out={}
        for index,p in enumerate(values):
            if not isinstance(p,dict) or "$ref" in p:
                gap(op,"Parameter reference not resolved");continue
            loc,name=p.get("in"),p.get("name")
            if loc not in ("query","path"):
                gap(op,"Header/cookie/other parameters require authorized manual review");continue
            if not isinstance(name,str) or not NAME.fullmatch(name):
                gap(op,"Unsupported parameter name");continue
            key=(loc,name)
            if key in out:raise ValueError("Duplicate parameter")
            if type(p.get("required",False)) is not bool:raise ValueError("Parameter required must be boolean")
            out[key]=(p,origin+"/"+str(index))
        return out
    for route,item in sorted(spec["paths"].items()):
        if not isinstance(route,str) or len(route)>130 or not ROUTE.fullmatch(route) or any(x in (".","..") for x in route.split("/")) or not isinstance(item,dict):raise ValueError("Unsupported or unreviewed route")
        if "$ref" in item:
            gap("Referenced path item","External/local reference not resolved");continue
        for method in METHODS:
            if method.lower() not in item:continue
            op=method+" "+route
            if operations and op not in operations:continue
            selected.add(op)
            if len(selected)>MAX_OPERATIONS:raise ValueError("Select fewer operations")
            data_op=item[method.lower()]
            if not isinstance(data_op,dict) or "$ref" in data_op:gap(op,"Operation reference not resolved");continue
            op_ptr=ptr("paths",route,method.lower())
            responses=data_op.get("responses",{})
            if not isinstance(responses,dict):raise ValueError("Malformed response declarations")
            codes=sorted(k for k in responses if re.fullmatch(r"(?:[1-5][0-9]{2}|[1-5]XX|default)",k))
            add(op,method,route,"operation",None,"known-valid-baseline",{"action":"obtain-reviewed-valid-baseline"},"Declared operation only","unconfirmed",op_ptr,codes)
            common=params(op,item.get("parameters",[]),ptr("paths",route,"parameters"))
            overrides=params(op,data_op.get("parameters",[]),op_ptr+"/parameters")
            for (loc,name),(p,pointer) in sorted({**common,**overrides}.items()):
                if loc=="path":gap(op,"Path omission changes route identity; not generated as a request mutation")
                field_cases(op,method,route,loc,name,p.get("schema"),p.get("required",False),pointer+"/schema",codes)
            if "requestBody" not in data_op:continue
            body=data_op["requestBody"]
            if not isinstance(body,dict) or "$ref" in body:
                gap(op,"Request body reference not resolved");continue
            content=body.get("content")
            if not isinstance(content,dict) or not isinstance(content.get("application/json"),dict):gap(op,"Non-JSON or unsupported request body media");continue
            schema=content["application/json"].get("schema")
            bodyptr=op_ptr+"/requestBody/content/application~1json/schema"
            if not isinstance(schema,dict) or COMPLEX & schema.keys() or schema.get("type")!="object" or not isinstance(schema.get("properties"),dict):
                gap(op,"Nested/composed/non-object request schema requires manual review");continue
            if type(body.get("required",False)) is not bool:raise ValueError("Request body required must be boolean")
            if body.get("required") is True:
                add(op,method,route,"body",None,"required-body-omission",{"action":"omit-body"},"Request body declared required","nonconformant",op_ptr+"/requestBody",codes)
            required=schema.get("required",[])
            if not isinstance(required,list) or any(not isinstance(k,str) for k in required) or len(required)!=len(set(required)) or set(required)-schema["properties"].keys():
                raise ValueError("Malformed required property inventory")
            for name,definition in sorted(schema["properties"].items()):
                field_cases(op,method,route,"body",name,definition,name in required,bodyptr+"/properties/"+name,codes)
            if schema.get("additionalProperties") is False and "patternProperties" in schema:
                gap(op,"Pattern properties require manual additional-property design")
            elif schema.get("additionalProperties") is False:
                add(op,method,route,"body",None,"unexpected-property",{"action":"add-unused-synthetic-field"},"Additional properties disallowed","nonconformant",bodyptr+"/additionalProperties",codes)
    if operations and set(operations)!=selected:raise ValueError("Requested operation absent from selected contract")
    if fingerprint(root,contract)!=sha:raise ValueError("Contract changed during test design")
    return {"application_id":app,"environment":environment,"revision":revision,"graph_digest":g["graph_digest"],
            "contract":{"path":contract,"sha256":sha},"operations":sorted(selected),"cases":cases,"gaps":gaps,
            "summary":{"draft_cases":len(cases),"operations":len(selected),"graph_linked_cases":sum(c["endpoint_node"] is not None for c in cases),"confirmed_business_expectations":0,"executed_cases":0},
            "limitations":["Only explicitly selected local reviewed OpenAPI contract declarations; no ref resolution or network access.","Cases are draft one-variable mutations of a reviewed valid baseline. Positive boundaries are not proof of full validity, negative status codes and actual behavior remain unconfirmed.","No automatic graph write, case promotion, execution or release authorization. Examples, raw enum values, descriptions, server URLs and credentials are not emitted."],"release_authorized":False}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--application-root",type=Path,required=True);p.add_argument("--environment",required=True);p.add_argument("--revision",required=True);p.add_argument("--contract",required=True);p.add_argument("--operation",action="append",default=[])
    a=p.parse_args()
    try:print(json.dumps(preview(a.application_root,a.environment,a.revision,a.contract,a.operation),indent=2,ensure_ascii=False));return 0
    except (ValueError,OSError,TypeError,KeyError,AttributeError,RecursionError) as exc:
        print("Draft test design rejected: "+str(exc),file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
