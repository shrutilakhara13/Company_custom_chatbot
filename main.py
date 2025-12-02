import requests

def fetchAndSaveToFile(url, path):
    r = requests.get(url)
    r.encoding = "utf-8"  # Ensure correct text decoding
    with open(path, "w", encoding="utf-8") as f:  # Specify UTF-8 encoding
        f.write(r.text)

url = "https://technologymindz.com/"
fetchAndSaveToFile(url, "data/times.html")
