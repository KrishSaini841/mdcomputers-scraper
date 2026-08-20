import requests
from bs4 import BeautifulSoup
import urllib.parse
import json


def scrape_mdcomputers(search_term):
    query = urllib.parse.quote(search_term)
    url = f"https://mdcomputers.in/?route=product/search&search={query}"

    # pretend to be a browser or they'll just 403 us
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
    }

    products = []

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')

        # 'product-layout' is what this theme uses for each product card
        product_items = soup.find_all('div', class_='product-layout')

        for item in product_items:
            title_tag = item.find('h4')
            title = title_tag.text.strip() if title_tag else "Title not found"

            # go for the discounted price first, fall back to regular price
            price_tag = item.find('span', class_='price-new')
            if not price_tag:
                price_tag = item.find('p', class_='price')

            price = price_tag.text.strip().split('\n')[0] if price_tag else "Price not found"

            link_tag = item.find('a')
            link = link_tag.get('href') if link_tag else "Link not found"

            products.append({
                "Company/Product Name": title,
                "Price": price,
                "Product Link": link
            })

        return products
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the webpage: {e}")
        return []


if __name__ == "__main__":
    search_query = "external harddrive"
    print(f"Scraping MDComputers for: '{search_query}'...\n")

    results = scrape_mdcomputers(search_query)

    if results:
        print(json.dumps(results, indent=4))
        print(f"\nTotal products found: {len(results)}")
    else:
        print("No products found or the HTML structure has changed.")