import json

REQUIRED_KEYS = [
    "drug_name",
    "url",
    "generic_name",
    "brand_names",
    "drug_class",
    "related_conditions"
]

def validate_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)

    print("Total records:", len(data))
    print("Starting validation...\n")

    errors = 0

    for i, item in enumerate(data):

        # Check required keys
        for key in REQUIRED_KEYS:
            if key not in item:
                print(f"Record {i} missing key: {key}")
                errors += 1

        # Type checks
        if not isinstance(item.get("drug_name"), str):
            print(f"Record {i} drug_name not string")
            errors += 1

        if not isinstance(item.get("url"), str):
            print(f"Record {i} url not string")
            errors += 1

        if not isinstance(item.get("brand_names"), list):
            print(f"Record {i} brand_names not list")
            errors += 1

        if not isinstance(item.get("related_conditions"), list):
            print(f"Record {i} related_conditions not list")
            errors += 1

    if errors == 0:
        print("\n✅ Validation Passed! No structure errors found.")
    else:
        print(f"\n❌ Found {errors} errors.")

validate_file("pilot_drugs_pqr_parsed.json")