import json

INPUT_FILE = "pilot_drugs_pqr_parsed.json"
OUTPUT_FILE = "pilot_drugs_pqr_cleaned.json"

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

cleaned = []
seen_drugs = set()

for item in data:

    # Deduplicate by drug name
    drug_name = item["drug_name"].strip()

    if drug_name in seen_drugs:
        continue

    seen_drugs.add(drug_name)

    # Clean fields
    item["drug_name"] = drug_name
    item["url"] = item["url"].strip()

    # Clean brand names
    item["brand_names"] = list(
        set([b.strip() for b in item["brand_names"] if b.strip()])
    )

    # Clean drug class
    item["drug_class"] = list(
        set([c.strip() for c in item["drug_class"] if c.strip()])
    )

    # Clean related conditions
    item["related_conditions"] = list(
        set([c.strip() for c in item["related_conditions"] if c.strip()])
    )

    cleaned.append(item)

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(cleaned, f, indent=2)

print("✅ Cleaning complete!")
print("Original records:", len(data))
print("Cleaned records:", len(cleaned))