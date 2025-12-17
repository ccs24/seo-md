# ❓ FAQ - Często Zadawane Pytania

## Instalacja i Konfiguracja

### Q: Jaką wersję Pythona potrzebuję?
**A:** Python 3.7 lub nowszy. Sprawdź: `python --version`

### Q: Jak zainstalować na Windows?
**A:**
```cmd
# 1. Pobierz Python z python.org
# 2. Podczas instalacji zaznacz "Add Python to PATH"
# 3. Otwórz CMD i uruchom:
pip install -r requirements.txt
```

### Q: Błąd "pip: command not found"?
**A:**
```bash
# Użyj python -m pip zamiast pip:
python -m pip install -r requirements.txt
```

---

## Działanie Programu

### Q: Czy program działa na stronach WordPress/Elementor?
**A:** TAK! Program działa na każdej stronie HTML, niezależnie od platformy (WordPress, Joomla, custom CMS, statyczne HTML).

### Q: Czy potrzebuję dostępu do serwera/FTP?
**A:** NIE. Program pobiera strony przez HTTP jak zwykła przeglądarka. Wystarczy że strona jest publicznie dostępna.

### Q: Jak szybko działa?
**A:**
- 1 strona: ~2-3 sekundy
- 100 stron (z delay=1.0): ~3-5 minut
- 100 stron (z delay=0.5): ~2 minuty

### Q: Czy mogę uruchomić równolegle na kilku domenach?
**A:** TAK, uruchom program w różnych terminalach z różnymi katalogami output:
```bash
# Terminal 1
python html_to_markdown_seo.py --file urls1.txt --output output1

# Terminal 2
python html_to_markdown_seo.py --file urls2.txt --output output2
```

---

## SEO i Treść

### Q: Czy program pobiera treść generowaną przez JavaScript?
**A:** NIE. Program pobiera tylko statyczny HTML. Jeśli twoja strona renderuje treść przez JS (React, Vue, Angular w SPA mode), musisz użyć Selenium lub Playwright.

**Jak sprawdzić?**
1. Otwórz stronę w przeglądarce
2. Kliknij prawym → "Wyświetl źródło strony" (Ctrl+U)
3. Szukaj swojej treści (Ctrl+F)
4. Jeśli nie ma → treść jest generowana przez JS

**Rozwiązanie dla JS-heavy stron:**
```python
# Zamiast requests użyj Playwright:
pip install playwright
playwright install chromium
# Modyfikuj kod aby używał Playwright zamiast requests
```

### Q: Czy program usuwa menu i sidebar?
**A:** TAK, używa biblioteki `readability-lxml` która automatycznie identyfikuje i usuwa:
- Menu nawigacyjne
- Sidebary
- Footery
- Reklamy
- Elementy nawigacyjne

Zostaje tylko główna treść artykułu/strony.

### Q: Co jeśli readability źle rozpoznaje treść?
**A:** Możesz:
1. Wyłączyć readability i pobierać całą stronę
2. Dodać custom CSS selector dla main content
3. Użyć BeautifulSoup z własnym selektorem

Przykład w kodzie:
```python
# Zamiast:
main_content = self.extract_main_content(html)

# Użyj:
soup = BeautifulSoup(html, 'html.parser')
main_content = soup.find('article') or soup.find('main')
```

### Q: Czy mogę zachować również menu/sidebar w osobnych sekcjach?
**A:** TAK, możesz zmodyfikować kod aby ekstraktować:
```python
soup = BeautifulSoup(html, 'html.parser')
menu = soup.find('nav')
sidebar = soup.find('aside')
main = soup.find('main')
# ... konwertuj osobno
```

---

## Metadata i SEO

### Q: Czy program wyciąga dane z Google Analytics/Tag Manager?
**A:** NIE. Program nie wykonuje JavaScriptu, więc skrypty analytics nie są uruchamiane. Ale metadata SEO (title, description, OG tags) są w HTML i są wyciągane.

### Q: Co z dynamicznymi meta tags (dodawanymi przez Yoast/Rank Math)?
**A:** Jeśli meta tags są w HTML (nawet generowane server-side przez WP), będą wyciągnięte. Sprawdź "Wyświetl źródło strony" - jeśli tam są, program je wyciągnie.

### Q: Czy program sprawdza hreflang?
**A:** TAK, wyciąga wszystkie linki `<link rel="alternate" hreflang="...">` z `<head>`.

### Q: A co z XML sitemap?
**A:** Program nie parsuje XML sitemap (to osobny plik). Ale masz `sitemap_to_urls.py` który może wyciągnąć listę URLs z sitemap.xml.

---

## Problemy i Rozwiązywanie

### Q: "403 Forbidden" lub "blocked by Cloudflare"?
**A:** Niektóre serwery blokują requesty od robotów. Rozwiązania:
```python
# Zmień User-Agent w kodzie (linia 24):
'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'

# Lub dodaj delay:
python html_to_markdown_seo.py --file urls.txt --delay 3.0
```

### Q: "SSL Certificate Error"?
**A:**
```python
# W kodzie, w __init__ dodaj:
self.session.verify = False  # TYLKO dla testów!
```
⚠️ Uwaga: To wyłącza weryfikację SSL - używaj tylko dla testów lokalnych!

### Q: Program pobiera tylko pierwsze 10 stron z listy?
**A:** Sprawdź czy w urls.txt nie ma pustych linii lub komentarzy które psują parsowanie. Program pomija linie z `#` i puste linie.

### Q: Konwersja Markdown jest zepsuta (dziwne znaki, brak formatowania)?
**A:**
1. Sprawdź encoding pliku HTML (powinno być UTF-8)
2. Sprawdź czy strona nie ma błędów w HTML (nie zamknięte tagi)
3. Spróbuj innego parsera: `html.parser` vs `lxml`

### Q: Obrazki mają błędne ścieżki?
**A:** Program konwertuje relatywne URLe na absolutne używając `urljoin()`. Jeśli to nie działa, sprawdź czy `<base href="...">` jest w `<head>`.

---

## Wydajność i Skala

### Q: Czy mogę analizować 1000+ stron?
**A:** TAK, ale:
1. Zwiększ delay żeby nie przeciążyć serwera: `--delay 2.0`
2. Uruchom w nocy (może trwać 30+ minut)
3. Rozważ parallelizację (podziel na partie po 100)

### Q: Jak przyspieszyć dla dużych list?
**A:**
```python
# Opcja 1: Zmniejsz delay (ostrożnie!)
--delay 0.3

# Opcja 2: Parallel processing (modyfikacja kodu)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(max_workers=5) as executor:
    executor.map(self.convert_url, urls)
```

### Q: Czy mogę zapisywać do bazy danych zamiast plików?
**A:** TAK, zmodyfikuj metodę `convert_url()` aby zapisywać do DB:
```python
import sqlite3
conn = sqlite3.connect('seo_analysis.db')
cursor.cursor()
cursor.execute('INSERT INTO pages VALUES (?, ?, ...)', (...))
```

---

## Analiza i Output

### Q: Jak najlepiej wysłać do ChatGPT/Claude?
**A:** Zależy od liczby stron:

**1-5 stron:** Skopiuj całe pliki .md
**5-20 stron:** Użyj Claude 3.5 Sonnet (200k context)
**20-100 stron:** Analizuj partiami lub użyj _SEO_REPORT.md

### Q: Jaki prompt użyć do analizy AI?
**A:** Zobacz przykłady w README.md sekcja "Przykładowe prompty do AI"

### Q: Czy AI może bezpośrednio edytować moje strony WordPress?
**A:** NIE. AI analizuje i daje rekomendacje. Zmiany musisz wprowadzić ręcznie w WordPress/Elementor lub przez WP REST API.

### Q: Jak wyeksportować raport do Excel/CSV?
**A:** Program zapisuje Markdown, ale możesz dodać export:
```python
import pandas as pd
df = pd.DataFrame(results)
df.to_csv('report.csv')
df.to_excel('report.xlsx')
```

### Q: Czy mogę porównać "przed" i "po" zmianach?
**A:** TAK!
```bash
# Przed zmianami
python html_to_markdown_seo.py --file urls.txt --output before/

# (wprowadź zmiany na stronie)

# Po zmianach
python html_to_markdown_seo.py --file urls.txt --output after/

# Porównaj
diff before/_SEO_REPORT.md after/_SEO_REPORT.md
```

---

## Zaawansowane

### Q: Czy mogę dodać własne metryki SEO?
**A:** TAK, edytuj `extract_metadata()`:
```python
# Dodaj np. word count w title:
metadata['title_word_count'] = len(title.split())

# Dodaj keywords density
text = soup.get_text()
keywords = ['sprzedaż', 'b2b', 'szkolenie']
for kw in keywords:
    metadata[f'density_{kw}'] = text.lower().count(kw)
```

### Q: Czy mogę integrować z Google Search Console?
**A:** Można połączyć dane! Po analizie, pobierz dane z GSC API i porównaj:
```python
from google.oauth2 import service_account
from googleapiclient.discovery import build

# Połącz z GSC API
# Pobierz CTR, impressions dla każdego URL
# Dołącz do raportu
```

### Q: Jak zautomatyzować daily/weekly?
**A:** Użyj cron (Linux/Mac) lub Task Scheduler (Windows):
```bash
# Crontab - codziennie o 2:00
0 2 * * * cd /path/to/script && python html_to_markdown_seo.py --file urls.txt
```

### Q: Czy mogę wysłać raport emailem?
**A:** TAK, dodaj na końcu `main()`:
```python
import smtplib
from email.mime.text import MIMEText

msg = MIMEText(open('markdown_output/_SEO_REPORT.md').read())
msg['Subject'] = 'SEO Report'
msg['From'] = 'bot@example.com'
msg['To'] = 'manager@example.com'

smtp = smtplib.SMTP('smtp.gmail.com', 587)
smtp.send_message(msg)
```

---

## Inne

### Q: Czy to legalne? Czy można używać komercyjnie?
**A:** TAK. Program tylko pobiera publiczne dane (jak przeglądarka). Nie łamie ToS. Możesz używać komercyjnie.

### Q: Czy kod jest open source?
**A:** Kod został dostarczony bez określonej licencji, możesz go modyfikować i używać według potrzeb.

### Q: Gdzie mogę zgłosić błąd lub poprosić o feature?
**A:** Możesz modyfikować kod według własnych potrzeb lub skontaktować się ze mną.

### Q: Czy mogę zlecić customizację programu?
**A:** Tak, program jest bazą którą możesz rozbudować o dodatkowe funkcje.

---

**Nie znalazłeś odpowiedzi? Sprawdź README.md lub zbadaj kod źródłowy!** 🔍
