import yaml
test = {
  "name": "example",
  "params": {},
  "activities": ["notebook1", "copy"],
  "dependsOn": [{"activity": "CopySales", "conditions": ["Succeeded"]}]
}

print(yaml.safe_dump(test, sort_keys=False))