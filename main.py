import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"
r = requests.get(url)
print(r.status_code)

soup = BeautifulSoup(r.text,"html.parser")
books = soup.find_all("article", class_="product_pod")
print(len(books))

for book in books:

    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_="price_color").text

    print(f"タイトル:{title}")
    print(f"価格:{price}")
    print("---------------------")