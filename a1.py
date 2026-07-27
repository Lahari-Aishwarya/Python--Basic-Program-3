import requests
from bs4 import BeautifulSoup

def scrape_top_headlines(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")
        headlines = soup.find_all("h2")
        return [headline.get_text(strip=True) for headline in headlines[:5]]
    else:
        raise ConnectionError(f"Failed to fetch page. Status code: {response.status_code}")

# Example Usage
print(scrape_top_headlines("https://news.ycombinator.com"))