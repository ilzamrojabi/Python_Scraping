from bs4 import BeautifulSoup
import requests


url = "http://127.0.0.1:5500/beautifulsoup/index.html"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("span", class_="category-badge")

for q in quotes:
    print(q.text)
