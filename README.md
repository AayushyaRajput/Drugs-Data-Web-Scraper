# Drugs-Data-Web-Scraper
This project extracts drug information from Drugs.com alphabetical listing pages (P–Z) and builds a structured dataset.

The scraper collects:

- Drug name
- Generic name
- Drug class
- Brand names
- Related conditions
- Drug page URL

The final output is stored in **JSON format**.

---

## Objective

The goal of this project was to:

- Design and validate a scraping approach using a pilot batch (P–R)
- Extract drug page URLs from listing pages (P–Z)
- Parse required drug information from each page
- Validate and clean the dataset
- Produce a final structured dataset

---

## Workflow

### Step 1 — Pilot Scraping (P–R)

- Tested scraping logic on letters **P, Q, R**
- Verified all required fields were extracted correctly
- Handled missing fields and page variations

---

### Step 2 — Handling 403 Blocking

- Direct HTTP requests were blocked (403 error)
- Used **Selenium browser automation** to load pages
- Extracted HTML and parsed data locally

---

### Step 3 — URL Collection

- Extracted drug URLs from alphabetical listing pages (P–Z)
- Collected all drug page links
- Removed duplicate URLs

---

### Step 4 — Data Extraction

From each drug page, extracted:

- Drug name
- Generic name
- Drug class
- Brand names
- Related conditions
- Source URL

---

### Step 5 — Data Cleaning

- Removed duplicates
- Normalized formatting
- Verified field types
- Handled missing values

---

### Step 6 — Quality Validation

- Validated JSON structure
- Checked required fields
- Manually verified sample records

---

## Final Output

- **Total Records:** 509
- **Output File:** `drugs_data.json`
- **Format:** JSON array of objects

### Example Output

```json
{
  "drug_name": "Pantoprazole",
  "url": "https://www.drugs.com/pantoprazole.html",
  "drug_class": "Proton pump inhibitors",
  "generic_name": "pantoprazole",
  "brand_names": ["Protonix"],
  "related_conditions": ["erosive esophagitis"]
}
