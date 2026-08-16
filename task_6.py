"""Interactive Web Scraping"""
import requests
from bs4 import BeautifulSoup

url = input("Enter website URL: ")
limit = int(input("How many titles do you want? "))

try:
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    titles = soup.find_all(["h1", "h2", "h3"])

    print("\nScraped Data:")

    for i, title in enumerate(titles[:limit], 1):
        print(i, title.get_text(strip=True))

except Exception as e:
    print("Error:", e)