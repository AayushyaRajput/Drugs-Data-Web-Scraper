import json

FILE = "final_drugs_data.json"

with open(FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

errors = []

for i, item in enumerate(data):

    if not isinstance(item.get("drug_name"), str):
        errors.append(f"Record {i}: drug_name must be string")

    if not isinstance(item.get("url"), str):
        errors.append(f"Record {i}: url must be string")

    if not isinstance(item.get("generic_name"), str):
        errors.append(f"Record {i}: generic_name must be string")

    if not isinstance(item.get("drug_class"), list):
        errors.append(f"Record {i}: drug_class must be list")

    if not isinstance(item.get("related_conditions"), list):
        errors.append(f"Record {i}: related_conditions must be list")

if errors:
    print("❌ Errors found:")
    for e in errors[:10]:
        print(e)
else:
    print("✅ Validation Passed — Dataset structure correct!")

print("Total records:", len(data))