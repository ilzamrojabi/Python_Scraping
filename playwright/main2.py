from playwright.sync_api import sync_playwright

def scrape_techblog():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto("http://127.0.0.1:5500/playwright/index.html")

        featured = page.query_selector("main .bg-white.rounded-xl.shadow-md.overflow-hidden.mb-8.card-hover")
        featured_data = {}
        if featured:
            featured_data = {
                "judul": featured.query_selector("h2").inner_text(),
                "kategori": featured.query_selector(".category-badge").inner_text(),
                "penulis": featured.query_selector(".font-medium").inner_text(),
            }

        articles = page.query_selector_all("main .grid article")
        all_articles = []
        for art in articles:
            data = {
                "judul": art.query_selector("h3").inner_text(),
                "kategori": art.query_selector(".category-badge").inner_text(),
                "penulis": art.query_selector(".fa-user + span").inner_text(),
            }
            all_articles.append(data)

        categories = []
        for li in page.query_selector_all(".bg-white.rounded-lg.shadow-md ul li"):
            name = li.query_selector("span").inner_text()
            count = li.query_selector(".bg-gray-200").inner_text()
            categories.append({"nama": name, "jumlah": count})

        browser.close()

        print("=== Featured Article ===")
        print(featured_data)
        print("\n=== Artikel Terbaru ===")
        for art in all_articles:
            print(art)
        print("\n=== Kategori Sidebar ===")
        for cat in categories:
            print(cat)


if __name__ == "__main__":
    scrape_techblog()
