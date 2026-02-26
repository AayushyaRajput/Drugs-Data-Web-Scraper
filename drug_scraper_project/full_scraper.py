from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import json
import time
import string

BASE_URL = "https://www.drugs.com/alpha/{}.html"
OUTPUT_FILE = "all_drug_urls.json"

# -----------------------------
# SETUP BROWSER
# -----------------------------
options = Options()

# remove headless for debugging (important for beginners)


options.add_argument("--start-maximized")
options.add_argument("--disable-blink-features=AutomationControlled")

driver = webdriver.Chrome(options=options)

all_urls = set()

# -----------------------------
# START FROM p → z (lowercase)
# -----------------------------
letters = list(string.ascii_lowercase)
start_index = letters.index("p")

for letter in letters[start_index:]:

    print(f"\nScraping {letter} page...")

    try:
        url = BASE_URL.format(letter)
        driver.get(url)

        # wait for page load
        time.sleep(5)

        links = driver.find_elements(By.CSS_SELECTOR, "ul.ddc-list-column-2 li a")

        print("Links found:", len(links))

        for link in links:
            href = link.get_attribute("href")
            if href:
                all_urls.add(href)

    except Exception as e:
        print("Error:", e)

driver.quit()

# -----------------------------
# SAVE RESULTS
# -----------------------------
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(list(all_urls), f, indent=2)

print("\n✅ Done!")
print("Total unique URLs:", len(all_urls))