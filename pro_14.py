import requests
from bs4 import BeautifulSoup

url = "https://www.lawstairs.com/"

# Website fetch karna
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

# 🔹 Website ka Title
title = soup.title.string.strip()
print("Website Title:", title)

# 🔹 Sab h2 headings nikalna
headings = soup.find_all("h2")
print("\nH2 Headings:")
for h in headings:
    print("-", h.text.strip())

    
