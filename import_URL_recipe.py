import requests
from bs4 import BeautifulSoup

url = "https://townandcountrymarkets.com/recipes/mushroom-ramen"
response = requests.get(url)
if response.status_code == 200:
    soup = BeautifulSoup(response.text, 'html.parser')
    # Extract and print content, e.g., all headings
    headings = [h.get_text() for h in soup.find_all(['h1', 'h2', 'h3'])]
    print(headings)
else:
    print(f"Failed to retrieve: {response.status_code}")