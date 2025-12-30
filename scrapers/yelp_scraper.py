from playwright.sync_api import sync_playwright
from typing import List, Dict

URL = "https://www.yellowpages.com/search?search_terms=Plumbers&geo_location_terms=Austin%2C+TX"


def scrape_yellowpages(limit: int = 5) -> List[Dict]:
    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=50)
        page = browser.new_page()

        print("Opening page...")
        page.goto(URL, timeout=60000)

        # HARD WAIT (important)
        page.wait_for_timeout(5000)

        # Scroll to trigger loading
        page.mouse.wheel(0, 3000)
        page.wait_for_timeout(3000)

        cards = page.locator("div.result")

        print(f"Found {cards.count()} cards")

        count = min(cards.count(), limit)

        for i in range(count):
            card = cards.nth(i)

            try:
                name = card.locator("a.business-name").inner_text()
            except:
                name = None

            try:
                phone = card.locator("div.phones").inner_text()
            except:
                phone = None

            try:
                rating = card.locator("div.ratings").inner_text()
            except:
                rating = None

            results.append({
                "name": name,
                "phone": phone,
                "rating": rating,
                "city": "Austin",
                "source": "yellowpages"
            })

        browser.close()

    return results


if __name__ == "__main__":
    print("Starting scraper...")
    data = scrape_yellowpages(limit=5)
    print("RESULT:")
    print(data)
