# TopicScout – Hacker News Scraper

Script modular în Python pentru extragerea și filtrarea articolelor de pe Hacker News pe baza unui cuvânt-cheie introdus de utilizator.

## Funcționalități
- Descarcă și validează pagina HTML (`requests`, `timeout`, gestionare erori HTTP/rețea)
- Parsează titlurile și link-urile cu `BeautifulSoup`
- Normalizează link-urile relative interne (`item?id=...`) către URL-uri complete
- Filtrează articolele case-insensitive după cuvântul-cheie dat
- Exportă rezultatele structurate în `.json` și `.txt`

## Instalare și rulare

```bash
git clone [https://github.com/](https://github.com/)<USERNAME>/topic-scout.git
cd topic-scout
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
python scraper.py