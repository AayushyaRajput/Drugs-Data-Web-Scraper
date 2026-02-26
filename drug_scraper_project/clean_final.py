import json

INPUT = "final_drugs_data.json"
OUTPUT = "drugs_data.json"

with open(INPUT, "r", encoding="utf-8") as f:
    data = json.load(f)

seen = set()
cleaned = []

for item in data:
    url = item["url"]

    if url in seen:
        continue

    seen.add(url)

    item["drug_name"] = item["drug_name"].strip()
    item["generic_name"] = item["generic_name"].strip()

    item["drug_class"] = [x.strip() for x in item["drug_class"] if x.strip()]
    item["related_conditions"] = [x.strip() for x in item["related_conditions"] if x.strip()]

    cleaned.append(item)

with open(OUTPUT, "w", encoding="utf-8") as f:
    json.dump(cleaned, f, indent=2)

print("✅ Cleaning complete!")
print("Final records:", len(cleaned))