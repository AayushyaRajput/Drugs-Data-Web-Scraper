from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import json
import time

INPUT_FILE = "all_drug_urls.json"
OUTPUT_FILE = "final_drugs_data.json"

# -----------------------------
# SETUP BROWSER
# -----------------------------
options = Options()
# options.add_argument("--headless") 
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

# -----------------------------
# LOAD URL LIST
# -----------------------------
with open(INPUT_FILE, "r", encoding="utf-8") as f:
    drug_urls = json.load(f)

print("Total URLs to parse:", len(drug_urls))

# -----------------------------
# PARSE FUNCTION
# -----------------------------
def parse_drug(url):
    print("Parsing:", url)

    driver.get(url)
    time.sleep(3)

    soup = BeautifulSoup(driver.page_source, "lxml")

    data = {
        "drug_name": "",
        "url": url,
        "generic_name": "",
        "drug_class": [],
        "related_conditions": []
    }

    # drug name
    h1 = soup.find("h1")
    if h1:
        data["drug_name"] = h1.text.strip()

    # subtitle info
    subtitle = soup.select_one("p.drug-subtitle")

    if subtitle:
        text = subtitle.get_text(" ", strip=True)

        if "Generic name:" in text:
            try:
                data["generic_name"] = text.split("Generic name:")[1].split("Brand")[0].strip()
            except:
                pass

        classes = subtitle.select("a")
        data["drug_class"] = [c.text.strip() for c in classes]

    # related conditions
    conditions = soup.select("a[href^='/condition/']")
    data["related_conditions"] = list(set([c.text.strip() for c in conditions]))

    return data

# -----------------------------
# RUN SCRAPER
# -----------------------------
results = []

for url in drug_urls:
    try:
        results.append(parse_drug(url))
    except Exception as e:
        print("Error:", e)

driver.quit()

# -----------------------------
# SAVE DATA
# -----------------------------
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

print("\n✅ Finished!")
print("Records saved:", len(results))