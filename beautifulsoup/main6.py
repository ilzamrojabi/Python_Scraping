from bs4 import BeautifulSoup
import requests
import re

html_text = requests.get('http://127.0.0.1:5500/beautifulsoup/index.html')
soup = BeautifulSoup(html_text.text, 'lxml')
articles = soup.select("main .grid article")

data = []

for art in articles:
    title = art.find("h3").get_text(strip=True)
    category = art.find("span", class_="category-badge").get_text(strip=True)
    desc = art.find("p").get_text(strip=True)
    image = art.find("img")["src"]
    author = art.select_one(".flex.items-center span").get_text(strip=True)
    date = art.select_one(".fa-calendar + span").get_text(strip=True)

    data.append({
        "judul": title,
        "kategori": category,
        "penulis": author,
        "tanggal": date,
        "gambar": image,
        "deskripsi": desc,
    })

for d in data:
    print(f"Judul           : {d['judul']}")
    print(f"Kategori        : {d['kategori']}")
    print(f"Penulis         : {d['penulis']}")
    print(f"Tanggal         : {d['tanggal']}")
    print(f"Gambar          : {d['gambar']}")
    print(f"Deskripsi       : {d['deskripsi']}")
    print("-" * 80)