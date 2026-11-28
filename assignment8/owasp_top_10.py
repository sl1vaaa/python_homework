import csv

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

url = "https://top10.owasp.org/2025/0x00_2025-Introduction/"

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

try:
    driver.get(url)

    wait = WebDriverWait(driver, 15)
    wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//h2[contains(., 'Introducing the OWASP Top 10:2025')]")
        )
    )

    vulnerability_links = driver.find_elements(
        By.XPATH,
        "//h2[contains(., 'Introducing the OWASP Top 10:2025')]"
        "/following-sibling::ul[1]/li/a"
    )

    results = []

    for link in vulnerability_links:
        title = link.text.strip()
        href = link.get_attribute("href")

        if title and href:
            results.append({
                "Title": title,
                "Link": href
            })

    print(results)

    with open("owasp_top_10.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["Title", "Link"])
        writer.writeheader()
        writer.writerows(results)

    print(f"\nSaved {len(results)} vulnerabilities to owasp_top_10.csv")

finally:
    driver.quit()
