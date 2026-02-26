from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import json
import time

BASE = "https://www.drugs.com"
letters = ["p", "q", "r"]   # pilot batch

# -----------------------------
# SETUP CHROME BROWSER
# -----------------------------
options = webdriver.ChromeOptions()

# IMPORTANT: keep headless OFF (site blocks sometimes)
# options.add_argument("--headless")

options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

wait = WebDriverWait(driver, 10)

# -----------------------------
# STEP 1 — COLLECT DRUG URLS
# -----------------------------
def get_drug_urls(letter):
    url = f"{BASE}/alpha/{letter}.html"
    print("\nOpening:", url)

    driver.get(url)

    # wait until listing appears
    wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "ul.ddc-list-column-2"))
    )

    soup = BeautifulSoup(driver.page_source, "lxml")

    # flexible selector (works with updated site)
    links = soup.select("ul.ddc-list-column-2 a")

    urls = []
    for link in links:
        href = link.get("href")

        if href and href.endswith(".html"):
            if href.startswith("/"):
                href = BASE + href
            urls.append(href)

    print(f"Found {len(urls)} urls for letter {letter}")
    return urls


drug_urls = []

for letter in letters:
    drug_urls.extend(get_drug_urls(letter))

# remove duplicates
drug_urls = list(set(drug_urls))

# pilot limit
drug_urls = drug_urls[:20]

print("\nTotal pilot URLs:", len(drug_urls))


# -----------------------------
# STEP 2 — PARSE DRUG PAGE
# -----------------------------
def parse_drug_page(url):
    print("Parsing:", url)

    driver.get(url)

    # wait until page loads
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "h1")))

    soup = BeautifulSoup(driver.page_source, "lxml")

    data = {
        "drug_name": "",
        "url": url,
        "generic_name": "",
        "brand_names": [],
        "drug_class": [],
        "related_conditions": []
    }

    # drug name
    h1 = soup.find("h1")
    if h1:
        data["drug_name"] = h1.text.strip()

    # subtitle block
    subtitle = soup.select_one("p.drug-subtitle")

    if subtitle:
        text = subtitle.get_text(" ", strip=True)

        # generic name
        if "Generic name:" in text:
            try:
                data["generic_name"] = (
                    text.split("Generic name:")[1]
                    .split("Brand")[0]
                    .strip()
                )
            except:
                pass

        # brand names
        if "Brand name:" in text or "Brand names:" in text:
            try:
                part = text.split("Brand")[-1]
                data["brand_names"] = [
                    x.strip() for x in part.split(",") if x.strip()
                ]
            except:
                pass

        # drug class (links)
        classes = subtitle.select("a")
        data["drug_class"] = [c.text.strip() for c in classes]

    # related conditions
    conditions = soup.select("a[href^='/condition/']")
    data["related_conditions"] = list(
        set([c.text.strip() for c in conditions if c.text.strip()])
    )

    return data


# -----------------------------
# STEP 3 — RUN PILOT SCRAPE
# -----------------------------
results = []

for url in drug_urls:
    try:
        results.append(parse_drug_page(url))
    except Exception as e:
        print("Error parsing:", url, e)


# -----------------------------
# STEP 4 — SAVE JSON
# -----------------------------
with open("pilot_drugs_pqr_parsed.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)

driver.quit()

print("\n✅ Pilot scraping complete!")
print("Total records:", len(results))