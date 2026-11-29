"""Baseline YAML and metadata checks, not Sigma semantic validation."""
from pathlib import Path
import sys
import uuid
import yaml
root = Path(__file__).resolve().parents[1]
files = sorted(p for p in root.rglob("*") if p.suffix in (".yml",".yaml") and ".github" not in p.parts and "sigma" in p.parts)
errors, warnings, ids = [], [], {}
class UniqueLoader(yaml.SafeLoader):
    pass
def mapping(loader,node,deep=False):
    loader.flatten_mapping(node)
    result={}
    for key_node,value_node in node.value:
        key=loader.construct_object(key_node,deep=deep)
        if key in result:
            raise ValueError(f"Duplicate mapping key: {key}")
        result[key]=loader.construct_object(value_node,deep=deep)
    return result
UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG,mapping)
for p in files:
    try:
        docs=list(yaml.load_all(p.read_text(encoding="utf-8"),Loader=UniqueLoader))
        if not docs: raise ValueError("Empty YAML")
        for d in docs:
            if not isinstance(d,dict): raise ValueError("Expected mapping")
            if not d.get("title"): raise ValueError("Missing title")
            if not ("detection" in d or "correlation" in d): raise ValueError("Missing detection or correlation")
            if "detection" in d:
                if not isinstance(d["detection"],dict) or not d["detection"].get("condition"): raise ValueError("Missing detection condition")
                if not isinstance(d.get("logsource"),dict): raise ValueError("Missing logsource mapping")
            ident=d.get("id")
            if ident:
                ident=str(uuid.UUID(str(ident)))
                if ident in ids: raise ValueError(f"Duplicate rule ID also in {ids[ident]}")
                ids[ident]=p
            else: warnings.append(f"{p.relative_to(root)}: missing ID")
            for field in ("status","level","description"):
                if not d.get(field): warnings.append(f"{p.relative_to(root)}: missing {field}")
    except Exception as e:
        errors.append(f"{p.relative_to(root)}: {e}")
for w in warnings: print("WARNING:",w)
for e in errors: print("ERROR:",e)
print(f"{len(files)} files; {len(ids)} unique IDs; {len(errors)} errors; {len(warnings)} warnings")
if not files: raise SystemExit("No Sigma files found")
sys.exit(bool(errors))
