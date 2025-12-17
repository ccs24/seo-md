# 📚 HTML to Markdown SEO Converter - Dokumentacja

Kompleksowe narzędzie do konwersji stron HTML na Markdown z pełną analizą SEO.

## 🚀 Szybki Start

Jeśli chcesz zacząć od razu, przeczytaj:
1. **[QUICKSTART.md](QUICKSTART.md)** - 5 minut do pierwszego rezultatu
2. **[CHEATSHEET.md](CHEATSHEET.md)** - Najważniejsze komendy

## 📖 Pełna Dokumentacja

### Podstawy
- **[README.md](README.md)** - Kompletna dokumentacja (ZACZNIJ TUTAJ)
  - Instalacja
  - Funkcje
  - Instrukcje użycia
  - Przykłady
  - Troubleshooting

### Pomocnicze Materiały
- **[FAQ.md](FAQ.md)** - Odpowiedzi na najczęstsze pytania
  - Instalacja i konfiguracja
  - Problemy z działaniem
  - SEO i treść
  - Wydajność
  - Zaawansowane użycie

- **[STRATEGY_EVALUATION.md](STRATEGY_EVALUATION.md)** - Analiza strategii
  - Mocne strony
  - Słabe strony
  - Rekomendacje
  - Alternatywne podejścia
  - Ocena: 8/10

- **[EXAMPLE_OUTPUT.md](EXAMPLE_OUTPUT.md)** - Przykładowy output
  - Zobacz jak wyglądają rezultaty
  - Format Markdown
  - Metadata SEO
  - Główna treść

## 🛠️ Pliki Programu

### Główne Skrypty
```
html_to_markdown_seo.py     # 🔧 Główny konwerter
demo.py                      # ⚡ Szybki test na 1 stronie
sitemap_to_urls.py          # 🗺️ Pobieranie URLs z sitemap
analyze_markdown.py         # 📊 Analiza wyników
```

### Pliki Konfiguracyjne
```
requirements.txt            # 📦 Wymagane biblioteki Python
urls.txt                    # 📝 Przykładowa lista URLs
```

## 📁 Struktura Projektu

```
projekt/
├── 📖 Dokumentacja
│   ├── README.md                    # Główna dokumentacja
│   ├── QUICKSTART.md                # 5-minutowy start
│   ├── CHEATSHEET.md                # Szybkie odniesienie
│   ├── FAQ.md                       # Najczęstsze pytania
│   ├── STRATEGY_EVALUATION.md       # Analiza strategii
│   └── EXAMPLE_OUTPUT.md            # Przykładowy output
│
├── 🔧 Programy
│   ├── html_to_markdown_seo.py     # Główny konwerter
│   ├── demo.py                      # Demo test
│   ├── sitemap_to_urls.py          # Sitemap → URLs
│   └── analyze_markdown.py         # Analiza wyników
│
├── ⚙️ Konfiguracja
│   ├── requirements.txt             # Python dependencies
│   └── urls.txt                     # Lista URLs
│
└── 📤 Output (generowany)
    └── markdown_output/
        ├── _SEO_REPORT.md          # Raport SEO
        └── *.md                     # Konwertowane strony
```

## 🎯 Recommended Reading Order

### Dla Początkujących:
1. **QUICKSTART.md** - Szybki start
2. **EXAMPLE_OUTPUT.md** - Zobacz jak to wygląda
3. **README.md** (sekcje: Instalacja, Użycie)
4. **CHEATSHEET.md** - Zapisz na później

### Dla Zaawansowanych:
1. **README.md** (pełna wersja)
2. **STRATEGY_EVALUATION.md** - Zrozum plusy i minusy
3. **FAQ.md** (sekcja: Zaawansowane)
4. Modyfikuj kod według potrzeb

### W razie Problemów:
1. **FAQ.md** (sekcja: Troubleshooting)
2. **README.md** (sekcja: Troubleshooting)
3. Sprawdź logi błędów
4. Test na pojedynczej stronie: `python demo.py`

## 📊 Use Cases

### 1. Analiza SEO (~100 stron)
```bash
python sitemap_to_urls.py https://example.com/sitemap.xml
python html_to_markdown_seo.py --file urls.txt
python analyze_markdown.py
# Zobacz _SEO_REPORT.md
```

### 2. Porównanie Przed/Po zmianach
```bash
python html_to_markdown_seo.py --file urls.txt --output before/
# (wprowadź zmiany na stronie)
python html_to_markdown_seo.py --file urls.txt --output after/
diff before/ after/
```

### 3. Analiza AI styl pisania
```bash
python html_to_markdown_seo.py --file urls.txt
# Wybierz 5-10 plików .md
# Wyślij do ChatGPT/Claude z promptem o spójność stylu
```

### 4. Konkurencja Benchmark
```bash
# Własna strona
python html_to_markdown_seo.py --file my_urls.txt --output mine/

# Konkurent
python html_to_markdown_seo.py --file competitor_urls.txt --output competitor/

# Porównaj w AI
```

## 🆘 Potrzebujesz Pomocy?

**Kolejność debugowania:**
1. Przeczytaj **FAQ.md** → większość problemów jest tam
2. Uruchom `python demo.py` → test na 1 stronie
3. Sprawdź `python --version` → min 3.7
4. Reinstaluj: `pip install -r requirements.txt --force-reinstall`

## 🎓 Dodatkowe Zasoby

### Python Basics
- https://python.org/downloads/
- https://docs.python.org/3/tutorial/

### Web Scraping
- BeautifulSoup: https://beautiful-soup-4.readthedocs.io
- Requests: https://requests.readthedocs.io

### Markdown
- https://www.markdownguide.org
- https://daringfireball.net/projects/markdown/

### SEO
- Google Search Central: https://developers.google.com/search
- Schema.org: https://schema.org

## 📝 Changelog

### v1.0 (2025-11-05)
- ✨ Główny konwerter HTML → Markdown
- ✨ Ekstrakcja pełnej metadata SEO
- ✨ Batch processing z rate limiting
- ✨ Automatyczny raport SEO
- ✨ Skrypt analizy wyników
- ✨ Helper do pobierania z sitemap
- 📖 Kompletna dokumentacja

## 📜 Licencja

Kod dostarczony "as-is" do użytku osobistego i komercyjnego.

## 🙏 Credits

Created with ❤️ by Claude (Anthropic)
For: CustomerCentric Selling Poland

---

## 🚦 Quick Decision Tree

**Nie wiesz od czego zacząć?**

```
START
  │
  ├─ Masz 5 minut? 
  │   └─ TAK → QUICKSTART.md
  │
  ├─ Chcesz zobaczyć przykład?
  │   └─ TAK → EXAMPLE_OUTPUT.md
  │
  ├─ Masz problem?
  │   └─ TAK → FAQ.md
  │
  ├─ Chcesz zrozumieć strategię?
  │   └─ TAK → STRATEGY_EVALUATION.md
  │
  └─ Potrzebujesz pełnej dokumentacji?
      └─ TAK → README.md
```

---

**Zaczynajmy! 🚀**

Sugeruję zacząć od **[QUICKSTART.md](QUICKSTART.md)** - w 5 minut zobaczysz czy to rozwiązanie dla Ciebie.
