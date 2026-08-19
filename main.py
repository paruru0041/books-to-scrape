import requests
from bs4 import BeautifulSoup
import pandas as pd

# 空のリストを作る
titles = []
prices = []

# 1~50ページを繰り返す
for page in range(1,51):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    print(url)

    # 今のページを取得
    r = requests.get(url)

    # 今のページのHTMLを取得
    soup = BeautifulSoup(r.text,"html.parser")

    # 今のページにある20冊を取得
    books = soup.find_all("article", class_="product_pod")

    # 20冊のタイトルと価格を取得
    for book in books:

        title = book.find("h3").find("a")["title"]
        price = book.find("p", class_="price_color").text

        titles.append(title)
        prices.append(price)

# 50ページ全部終わってから表を作る
data = {"タイトル": titles, "価格": prices}
df = pd.DataFrame(data)

# 価格の文字列から£を削除してfloat型に変換
df["価格"] = (
    df["価格"]
    .str.replace("Â£", "", regex=False)
    .astype(float)
)

print(df["価格"].mean())  # 平均価格
print(df["価格"].max())   # 最高価格
print(df["価格"].min())   # 最低価格

# CSVに保存する
df.to_csv("books.csv", index=False, encoding="utf-8-sig")


print("CSVへの保存が完了しました")
print(f"取得したデータの件数: {len(df)}")