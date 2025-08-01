import requests
from bs4 import BeautifulSoup

def get_college_context():
    url = "https://drait.edu.in/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract visible paragraphs and headers
    texts = []
    for tag in soup.find_all(['p', 'h1', 'h2', 'h3', 'h4', 'li']):
        content = tag.get_text(strip=True)
        if content and len(content) > 30:  # Skip short/irrelevant lines
            texts.append(content)

    # Join all the clean content into a single context string
    full_context = "\n".join(texts)

    return full_context

# For testing purpose
if __name__ == "__main__":
    print(get_college_context())