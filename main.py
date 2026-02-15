import requests
from bs4 import BeautifulSoup
import sqlite3
from datetime import datetime

now=datetime.now().strftime("%Y-%m-%d")
print(now)

url = "https://www.kitapyurdu.com/cok-satan-kitaplar/haftalik/1.html"
headers = {    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}
resp = requests.get(url, headers=headers)
print(f"Status Code: {resp.status_code}")

soup = BeautifulSoup(resp.text, "html.parser")

items_name = soup.find_all(class_="ky-product-title")
items_name=items_name[0:10:2]
book_name=[]

for item in items_name:
    item=list(item)
    print(item)
    book_name.append(item)

print(book_name)

items_price = soup.find_all(class_="ky-product-price")
items_price=items_price[0:5:1]
book_price=[]

for item in items_price:
    item=list(item)
    item=item[0]
    book_price.append(item)
book_price=[oge.strip() for oge in book_price]
print(book_price)

book_name_price=[
    (book[0], float(price.replace(",",".")),now)
    for book, price in zip(book_name, book_price)
]

print(book_name_price)



import time


con = sqlite3.connect("library.db")
cursor=con.cursor()
sorgu="CREATE TABLE IF NOT EXISTS kitaplık(book_id INTEGER PRIMARY KEY AUTOINCREMENT,book_name TEXT,book_price REAL,date_added TEXT)"
cursor.execute(sorgu)
sql="INSERT INTO kitaplık (book_name, book_price,date_added) VALUES(?,?,?)"
cursor.executemany(sql, book_name_price)
con.commit()
cursor.execute("SELECT * FROM kitaplık")
print(cursor.fetchall())
con.close()