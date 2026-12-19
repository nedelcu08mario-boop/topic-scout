import requests
from bs4 import BeautifulSoup
import json
headers={"User-Agent": "Mozilla/5.0"}

def fetch_page(url):
    try:
        page = requests.get(url,headers=headers ,timeout=10)
        page.raise_for_status()
        return page.text
    except requests.RequestException as e:
        print(f"Eroare :{e}")
        return None
def parse_articole(html,keyword):
    soup = BeautifulSoup(html,"html.parser")
    articole = soup.select("span.titleline > a")
    rezultate=[]
    for element in articole:
        tex = element.getText().strip()
        link = element.get("href")
        if link.startswith("item?"):
            link = "https://news.ycombinator.com/" + link
        if keyword.lower() in tex.lower():
            rezultate.append({"titlu": tex, "link": link})
    return rezultate
def save_json(filepath,data):
    with open(filepath ,"w",encoding="utf-8") as f:
        json.dump(data,f,indent=4,ensure_ascii=False)
def save_report(filepath,data):
    with open(filepath , "w", encoding="utf-8") as f:
        for item in data:
            f.write(f"Titlu: {item['titlu']}\nLink: {item['link']}\n\n")

def main():
    Base_url = input("URL: ").strip()
    keyword = input("Keyword: ").strip()
    html = fetch_page(Base_url)
    if html is None:
        return
    articole = parse_articole(html, keyword)
    if articole:
        save_json(f"articole_{keyword}.json", articole)
        save_report(f"articole_{keyword}_report.txt", articole)

if __name__ == "__main__":
    main()


