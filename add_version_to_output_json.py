import json

VERSION = "1.0.0"

with open("output.json", "r") as f:
    data = json.load(f)

for obj in data:
    obj["version"] = VERSION

with open("output.json", "w") as f:
    json.dump(data, f, indent=2)

print(f"Added version {VERSION} to all objects in output.json")
