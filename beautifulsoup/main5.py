from bs4 import BeautifulSoup
import requests

with open("indexs.html") as fp:
    soup = BeautifulSoup(fp, 'html.parser')


# 1. select() & select_one()
# Mencari elemen pakai CSS selector (mirip jQuery / CSS biasa).
# Lebih fleksibel dari find/find_all.&
print("1. select() & select_one():")
print("Semua h2:", [h.text for h in soup.select("h2")])
print("Satu h2:", soup.select_one("h2").text)


# 2. .get_text() / .text
# Ambil teks dari sebuah elemen.
# sama dengan p.text
print("\n2. get_text / text:")
p = soup.find("p")
print("p.get_text():", p.get_text())
print("p.text:", p.text)


# 3. .get('attribute')
# Ambil nilai atribut (misalnya href, src, id, class, dll).
print("\n3. .get('attribute'):")
a = soup.find("a")
print("Href:", a.get("href"))


# 4. .parent, .parents
# Navigasi ke elemen induk (parent).
print("\n4. parent & parents:")
print("Parent dari h2:", soup.find("h2").parent.name)
print("Semua parents dari h2:", [tag.name for tag in soup.find("h2").parents])


# 5. .children, .contents, .descendants
# Ambil elemen anak (child) di dalam sebuah tag.
print("\n5. children, contents, descendants:")
div = soup.find("div", class_="artikel")
print("Children:", [c.name for c in div.children if c.name])
print("Contents:", [c.name for c in div.contents if hasattr(c, "name")])
print("Descendants:", [d.name for d in div.descendants if hasattr(d, "name")])


# 6. .next_sibling / .previous_sibling
# Navigasi ke elemen saudara (sibling)
print("\n6. next_sibling & previous_sibling:")
h2 = soup.find("h2")
print("Next sibling:", h2.next_sibling.name)
print("Previous sibling:", h2.previous_sibling)

# 7. .find_parent() / .find_parents()
# Cari parent tertentu dari sebuah elemen.
print("\n7. find_parent / find_parents:")
print("find_parent div:", h2.find_parent("div")["class"])
print("find_parents:", [p.name for p in h2.find_parents()])


# 8. .find_next_sibling() / .find_previous_sibling()
# Cari saudara (sibling) berdasarkan kondisi.
print("\n8. find_next_sibling / find_previous_sibling:")
print("find_next_sibling:", h2.find_next_sibling("p").text)


# 9. .decompose()
# Hapus elemen dari tree (berguna kalau mau buang script/iklan).
print("\n9. decompose:")
for script in soup.find_all("script"):
    script.decompose()
print("Setelah decompose, ada script?:", soup.find("script"))


# 10. .strip()
# Membersihkan spasi/tab/enter dari teks hasil scraping.
print("\n10. strip():")
print("Teks dengan strip:", soup.find("p").get_text().strip())
