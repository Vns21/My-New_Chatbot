import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://drait.edu.in/"
HEADERS = {"User-Agent": "Mozilla/5.0"}
visited = set()
full_text = []

def get_text_from_url(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")
        texts = []

        for tag in soup.find_all(['p', 'h1', 'h2', 'h3', 'h4', 'li']):
            content = tag.get_text(strip=True)
            if content and len(content) > 20:
                texts.append(content)

        return soup, "\n".join(texts)
    except Exception as e:
        print(f"❌ Failed to load {url}: {e}")
        return None, ""

def crawl(url):
    if url in visited:
        return
    visited.add(url)
    print(f"🔍 Crawling: {url}")
    soup, text = get_text_from_url(url)
    if soup:
        full_text.append(text)

        # Crawl only department and faculty-related links inside the page
        for link in soup.find_all("a", href=True):
            href = link['href']
            full_url = urljoin(url, href)
            if (
                "department" in href.lower() or
                "faculty" in href.lower() or
                "dept" in href.lower()
            ):
                if full_url.startswith(BASE_URL) and full_url not in visited:
                    crawl(full_url)

# 🔹 Start with main important pages
important_pages = [
    BASE_URL,
    urljoin(BASE_URL, "about.php"),
    urljoin(BASE_URL, "Principal.php"),
    urljoin(BASE_URL, "departments.php"),
    urljoin(BASE_URL, "contact.php"),
]

for page in important_pages:
    crawl(page)

# 🔹 Save to file
with open("college_context.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(full_text))

print("✅ Done! All major departments and faculty info saved to college_context.txt")
