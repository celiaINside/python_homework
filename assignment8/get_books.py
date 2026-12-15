from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import pandas as pd
import json
driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))

driver.get("https://books.toscrape.com/")

books = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
print(len(books))

# Find the element that contains the title.

results = []

for book in books:
    title_element = book.find_element(By.CSS_SELECTOR, "h3 a")
    title = title_element.get_attribute('title')
    results.append(title)

print('Books listed:', results)

# Find the element that contains the price, and get its text.

price_container = book.find_element(By.CSS_SELECTOR, "div.product_price")
price_element = price_container.find_element(By.CSS_SELECTOR, "p.price_color")
price = price_element.text

for book in books:
    price_element = book.find_element(By.CSS_SELECTOR, "p.price_color")
    results.append(price_element.text)

print("Book prices:", results)

# Find the element that contains the star rating. Since the rating is encoded in the class name (for example, star-rating Three), 
# you need to get the class attribute and extract the rating word from it.

rating_element = book.find_element(By.CSS_SELECTOR, "p.star-rating")
rating = rating_element.get_attribute('class')
rating_word = rating.split()[1]
results.append(rating_word)

print("Book ratings:", results)

# Create a dict that stores these three values with the keys Title, Price, and Rating. Then append that dict to your results list.

book_info = {
    'Title': title,
    'Price': price,
    'Rating': rating_word
}

results.append(book_info)

results = []

for book in books:
    # Extract title
    title_element = book.find_element(By.CSS_SELECTOR, "h3 a")
    title = title_element.get_attribute('title')

    # Extract price
    price_element = book.find_element(By.CSS_SELECTOR, "p.price_color")
    price = price_element.text

    # Extract rating
    rating_element = book.find_element(By.CSS_SELECTOR, "p.star-rating")
    rating = rating_element.get_attribute('class')
    rating_word = rating.split()[1]

    # Create dictionary
    book_info = {
        'Title': title,
        'Price': price,
        'Rating': rating_word
    }

    # Append dictionary to results
    results.append(book_info)

print(results)

df = pd.DataFrame(results)
print(df)

# Task 4: Write out the Data
df.to_csv('get_books.csv', index=False)

with open('get_books.json', 'w') as file:
    json.dump(results, file, indent=4, ensure_ascii=False)

# Task 5: Ethical Web Scraping
# See ethical_scraping.txt file.

# Task 6: Scraping Structured Data
# See owasp_top_10.py file.
