# 📋 Cheat Sheet - Najważniejsze Komendy

## ⚡ Instalacja
```bash
pip install -r requirements.txt
```

## 🚀 Podstawowe użycie

### Pojedyncza strona
```bash
python html_to_markdown_seo.py --url https://example.com
```

### Lista stron z pliku
```bash
python html_to_markdown_seo.py --file urls.txt
```

### Z custom opcjami
```bash
python html_to_markdown_seo.py \
  --file urls.txt \
  --output my_output \
  --delay 2.0
```

## 🛠️ Pomocnicze skrypty

### Szybki demo test
```bash
python demo.py
```

### Pobierz URLs z sitemap
```bash
python sitemap_to_urls.py https://example.com/sitemap.xml
```

### Analizuj wygenerowane pliki
```bash
python analyze_markdown.py
python analyze_markdown.py --directory my_output
```

## 📁 Struktura plików

```
projekt/
├── html_to_markdown_seo.py    # 🔧 Główny program
├── requirements.txt             # 📦 Zależności
├── urls.txt                     # 📝 Lista URLs
├── demo.py                      # ⚡ Szybki test
├── sitemap_to_urls.py          # 🗺️ Import z sitemap
├── analyze_markdown.py         # 📊 Analiza wyników
├── README.md                    # 📖 Pełna dokumentacja
├── QUICKSTART.md                # 🚀 Szybki start
├── FAQ.md                       # ❓ Najczęstsze pytania
└── markdown_output/             # 📤 Output (generowany)
    ├── _SEO_REPORT.md          # Raport
    └── *.md                     # Strony
```

## 📊 Parametry programu głównego

| Parametr | Alias | Opis | Default |
|----------|-------|------|---------|
| `--url` | `-u` | Pojedynczy URL | - |
| `--file` | `-f` | Plik z URLs | - |
| `--output` | `-o` | Katalog output | `markdown_output` |
| `--delay` | `-d` | Delay (sek) | `1.0` |

## 🔍 Format urls.txt

```txt
# Komentarze z # są ignorowane
https://example.com/page1
https://example.com/page2
# https://example.com/skip-this

# Puste linie są ignorowane
```

## 📤 Przykładowy workflow

```bash
# 1. Pobierz URLs z sitemap
python sitemap_to_urls.py https://customercentric.pl/sitemap.xml

# 2. Konwertuj wszystkie strony
python html_to_markdown_seo.py --file urls.txt

# 3. Zobacz raport
cat markdown_output/_SEO_REPORT.md

# 4. Szczegółowa analiza
python analyze_markdown.py

# 5. Zobacz przykładowy output
cat markdown_output/index.md
```

## 🎯 Szybkie akcje

### Testuj jedną stronę przed batch
```bash
python html_to_markdown_seo.py --url https://example.com/test-page
```

### Przyspiesz dla dużych list
```bash
python html_to_markdown_seo.py --file urls.txt --delay 0.5
```

### Spowolnij dla ostrożności
```bash
python html_to_markdown_seo.py --file urls.txt --delay 3.0
```

### Różne outputy dla różnych projektów
```bash
python html_to_markdown_seo.py --file client1.txt --output client1_md
python html_to_markdown_seo.py --file client2.txt --output client2_md
```

## 💡 Prompty do AI

### Analiza spójności
```
Przeanalizuj te strony pod kątem spójności:
1. Ton komunikacji
2. Struktura H1-H6
3. Długość Title/Description
4. Formatowanie

[wklej pliki .md]
```

### Quick wins SEO
```
Na podstawie tego raportu SEO, podaj 5 najważniejszych 
działań do poprawy rankingu:

[wklej _SEO_REPORT.md]
```

### Porównanie konkurencji
```
Porównaj strukturę i styl tych stron:
- Moja: [wklej]
- Konkurent 1: [wklej]
- Konkurent 2: [wklej]

Co mogę poprawić?
```

## 🐛 Debugging

### Problem z instalacją
```bash
python --version  # Sprawdź wersję (min 3.7)
pip --version     # Sprawdź pip
pip install -r requirements.txt --verbose
```

### Problem z pobieraniem
```bash
# Test pojedynczej strony z verbose
python -c "
import requests
r = requests.get('https://example.com')
print(r.status_code)
print(len(r.text))
"
```

### Sprawdź encoding
```bash
file -i markdown_output/index.md  # Linux/Mac
```

## 📈 Monitoring wydajności

### Zmierz czas konwersji
```bash
time python html_to_markdown_seo.py --file urls.txt
```

### Policz pliki
```bash
ls -1 markdown_output/*.md | wc -l
```

### Rozmiar outputu
```bash
du -sh markdown_output/
```

## 🔐 Dobre praktyki

✅ **Przed uruchomieniem:**
- Testuj na 1-2 stronach
- Sprawdź czy urls.txt jest poprawny
- Użyj sensownego delay (≥1.0)

✅ **Podczas działania:**
- Monitoruj logi w terminalu
- Nie przerywaj (Ctrl+C tylko w razie potrzeby)

✅ **Po zakończeniu:**
- Sprawdź _SEO_REPORT.md
- Przejrzyj kilka plików .md
- Uruchom analyze_markdown.py

## 🎓 Przydatne linki

- **Python:** https://python.org
- **BeautifulSoup:** https://beautiful-soup-4.readthedocs.io
- **Markdown syntax:** https://www.markdownguide.org

## 💾 Backup

### Przed dużymi zmianami
```bash
cp -r markdown_output/ markdown_output_backup_$(date +%Y%m%d)/
```

### Eksport do CSV (opcjonalnie)
```python
# W analyze_markdown.py dodaj:
import pandas as pd
df = pd.DataFrame(results)
df.to_csv('report.csv', index=False)
```

---

**Szybkie odniesienie - zawsze pod ręką!** 📌
