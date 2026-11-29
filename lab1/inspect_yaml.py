import json, yaml
doc = yaml.safe_load(open("lab1/sample.yml"))
print(json.dumps(doc, indent=2, default=str))
print("Top-level keys:", list(doc.keys()))
print("Type of steps:", type(doc["jobs"]["build"]["steps"]).__name__)