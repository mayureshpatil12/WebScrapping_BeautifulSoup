
import requests
from bs4 import BeautifulSoup
import pandas as pd


url = "https://www.amazon.in/s?k=iphone"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36"
}

# HTTP request 
response = requests.get(url, headers=headers)


if response.status_code == 200:
    soup = BeautifulSoup(response.content, "html.parser")

    products = soup.select("div.s-main-slot div.s-result-item")

    titles = []
    prices = []

    for product in products:
        title_tag = product.select_one("h2 span")
        price_tag = product.select_one("span.a-price > span.a-offscreen")

        if title_tag and price_tag:
            titles.append(title_tag.get_text(strip=True))
            prices.append(price_tag.get_text(strip=True))

    print(f"Total Products Extracted: {len(titles)}")

    
    data = {
        'Model': titles,
        'Prices': prices
    }

    df = pd.DataFrame(data)
    df.to_csv("amazon_iphone_data.csv", index=False, encoding='utf-8-sig')
    print("Data saved to amazon_iphone_data.csv")

else:
    print("Failed to fetch Amazon page. Status code:", response.status_code)

