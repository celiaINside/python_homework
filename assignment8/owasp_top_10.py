from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import json
import csv
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

driver.get("https://top10.owasp.org/2025/")

links = driver.find_elements(By.XPATH, "//a[contains(@href, '_2025-') and contains(., ':2025 -')]")

results = []

for link in links:
    title = link.get_attribute('textContent').strip()
    href = link.get_attribute('href')

    vulnerability = {
        'Title': title,
        'URL': href
    }

    results.append(vulnerability)

print(len(links))
for link in links:
    print(link.get_attribute('href'))
    print(link.get_attribute('textContent').strip())
    print('---')

print(results)

with open('owasp_top_10.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "URL"])
    for vulnerability in results:
        writer.writerow([vulnerability["Title"], vulnerability["URL"]])


