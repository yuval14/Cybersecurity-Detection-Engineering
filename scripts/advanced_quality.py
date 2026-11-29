"""Generate reproducible parsing and ATT&CK candidate mapping evidence."""
import json, re, hashlib, sys
from pathlib import Path
from importlib.metadata import version
from urllib.request import urlopen
from sigma.collection import SigmaCollection
import yaml
ROOT=Path(__file__).resolve().parents[1]
files=sorted(p for p in ROOT.rglob("*.yml") if "sigma" in p.parts and ".github" not in p.parts)
docs=[]
for p in files:
    for d in yaml.safe_load_all(p.read_text(encoding="utf-8")):
        docs.append((p,d))
report={"pysigma_version":version("pysigma"),"files":len(files),"rules":[],"collection_resolution":"not run"}
try:
    SigmaCollection.from_dicts([d for _,d in docs])
    report["collection_resolution"]="passed"
except Exception as e:
    report["collection_resolution"]=str(e)
for p,d in docs:
    row={"path":str(p.relative_to(ROOT)),"id":d.get("id"),"title":d.get("title"),"parse":"not run","attack_tags":[],"strategy_candidates":[],"functional_validation":"not tested","stp_assessment":"not run"}
    try:
        SigmaCollection.from_dicts([d for _,d in docs] if "correlation" in d else [d])
        row["parse"]="passed"
    except Exception as e:
        row["parse"]="failed"
        row["error"]=str(e)
    row["attack_tags"]=[t.upper().replace("ATTACK.","") for t in d.get("tags",[]) if re.fullmatch(r"attack\.t\d{4}(?:\.\d{3})?",t,re.I)]
    report["rules"].append(row)
url="https://raw.githubusercontent.com/mitre-attack/attack-stix-data/master/enterprise-attack/enterprise-attack.json"
try:
    with urlopen(url,timeout=60) as response:
        raw=response.read()
    objects=json.loads(raw)["objects"]
    active={o["id"]:o for o in objects if not o.get("revoked") and not o.get("x_mitre_deprecated")}
    def ext(o):
        return next((x.get("external_id") for x in o.get("external_references",[]) if x.get("source_name")=="mitre-attack"),None)
    lookup={}
    for o in active.values():
        if o["type"]=="relationship" and o.get("relationship_type")=="detects":
            s=active.get(o.get("source_ref"),{}); t=active.get(o.get("target_ref"),{})
            if s.get("type")=="x-mitre-detection-strategy" and t.get("type")=="attack-pattern" and ext(t):
                lookup.setdefault(ext(t),[]).append({"id":ext(s),"name":s.get("name"),"technique":ext(t)})
    for r in report["rules"]:
        r["strategy_candidates"]=[s for tag in r["attack_tags"] for s in lookup.get(tag,[])]
    report["attack_source"]={"url":url,"sha256":hashlib.sha256(raw).hexdigest(),"status":"loaded"}
except Exception as e:
    report["attack_source"]={"url":url,"status":"unavailable","error":str(e)}
report["summary"]={"parsed":sum(r["parse"]=="passed" for r in report["rules"]),"failed":sum(r["parse"]=="failed" for r in report["rules"]),"candidate_mapped":sum(bool(r["strategy_candidates"]) for r in report["rules"]),"functional_tests":0,"stp_scored":0}
out=ROOT/"quality-report.json"
out.write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report["summary"]))
print("Collection resolution:",report["collection_resolution"])
for r in report["rules"]:
    if r["parse"]=="failed": print(r["path"],r["error"])
sys.exit(bool(report["summary"]["failed"] or report["collection_resolution"]!="passed" or report["attack_source"]["status"]!="loaded"))
