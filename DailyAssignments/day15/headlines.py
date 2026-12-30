import requests
from bs4 import BeautifulSoup

URL = "https://www.bbc.com/news"

headers = {"User-Agent": "Mozilla/5.0"}

try:
    # Fetch BBC News website
    page = requests.get(URL, headers=headers, timeout=10)

    # Check HTTP status code before parsing
    if page.status_code != 200:
        print(f"HTTP Error: {page.status_code}")
    else:
        # Parse HTML
        soup = BeautifulSoup(page.text, "html.parser")

        # Extract headlines using the verified selector
        items = soup.select('h2[data-testid="card-headline"]')

        headlines = []

        for item in items:
            headline = " ".join(
                item.get_text(" ", strip=True).split()
            )

            # Skip empty and duplicate headlines
            if headline and headline not in headlines:
                headlines.append(headline)

            # Stop after collecting five headlines
            if len(headlines) == 5:
                break

        # Print numbered headlines
        for i, headline in enumerate(headlines, 1):
            print(f"{i}. {headline}")

        # Handle fewer than five headlines
        if len(headlines) < 5:
            print(f"Warning: Only {len(headlines)} headlines found.")

except requests.exceptions.RequestException as error:
    print(f"Error fetching news: {error}")