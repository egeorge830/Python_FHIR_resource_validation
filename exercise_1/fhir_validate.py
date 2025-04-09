import requests
import json
from pathlib import Path

data_dir = Path.cwd() / "data"

with open(data_dir / "patient_1.json") as f:
    patient_resource = json.load(f)

response = requests.post(
    "http://137.184.71.65:8080/fhir/Patient/$validate",
    headers={"Content-Type": "application/fhir+json"},
    json=patient_resource
)

print(response.status_code)
print(json.dumps(response.json(), indent=2))