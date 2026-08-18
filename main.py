import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"
r = requests.get(url)

soup = BeautifulSoup(r.text,"html.parser")
books = soup.find_all("article", class_="product_pod")

titles = []
prices = []

for book in books:

    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_="price_color").text

    titles.append(title)
    prices.append(price)

data = {"タイトル": titles, "価格": prices}
df = pd.DataFrame(data)

df.to_csv("books.csv", index=False, encoding="utf-8-sig")


print("CSVへの保存が完了しました")