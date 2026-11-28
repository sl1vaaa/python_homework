import pandas as pd
import json

from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


#Task 1

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://books.toscrape.com/")

books = driver.find_elements(By.TAG_NAME, "article")

results = []

for book in books:
    title_element = book.find_element(By.CSS_SELECTOR, "h3 a")
    title = title_element.get_attribute("title")

    price_element = book.find_element(By.CLASS_NAME, "price_color")
    price = price_element.text

    rating_element = book.find_element(By.CLASS_NAME, "star-rating")
    rating_class = rating_element.get_attribute("class")
    rating = rating_class.split()[-1]

    book_data = {
        "Title": title,
        "Price": price,
        "Rating": rating
    }

    results.append(book_data)

#Task 2

df = pd.DataFrame(results)
print(df)

df = pd.DataFrame(results)
print(df)

df.to_csv("get_books.csv", index=False)

with open("get_books.json", "w") as file:
    json.dump(results, file, indent=4)

driver.quit()