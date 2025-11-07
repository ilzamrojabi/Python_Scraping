from playwright.sync_api import sync_playwright

pw = sync_playwright().start()

browser = pw.chromium.launch(headless=True)

page = browser.new_page()
page.goto("http://127.0.0.1:5500/playwright/index.html")

print(page.content())
print(page.title())
page.screenshot(path="gambar.png")

browser.close()