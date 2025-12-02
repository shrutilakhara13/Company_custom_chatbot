from bs4 import BeautifulSoup

def extract_text_from_html(path):
    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    # Use lxml or fallback parser if not installed
    try:
        soup = BeautifulSoup(html, "lxml")
    except Exception:
        soup = BeautifulSoup(html, "html.parser")

    # Remove scripts, styles, and irrelevant tags
    for script in soup(["script", "style", "noscript"]):
        script.extract()

    text = soup.get_text(separator="\n")  # Get readable text
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    clean_text = "\n".join(lines)
    return clean_text


# Extract text
html_text = extract_text_from_html("data/times.html")

# Save to a text file
output_path = "data/clean_text.txt"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_text)

print(f" Cleaned text has been saved to: {output_path}")
