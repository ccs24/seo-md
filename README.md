# HTML to Markdown SEO Converter 📊

Program do konwersji stron HTML na Markdown z pełną analizą SEO - idealny do przygotowania danych do analizy przez ChatGPT/Claude.

## 🎯 Funkcje

### Zachowuje wszystkie kluczowe elementy SEO:
- ✅ **Meta tags**: Title, Description, Robots
- ✅ **Canonical URLs**
- ✅ **Open Graph tags** (Facebook/LinkedIn)
- ✅ **Twitter Card tags**
- ✅ **Hreflang** (wersje językowe)
- ✅ **Schema.org** (structured data w JSON-LD)
- ✅ **Nagłówki H1-H6** z hierarchią
- ✅ **Obrazki z ALT i TITLE**
- ✅ **Linki** z oznaczeniem INTERNAL/EXTERNAL
- ✅ **Ukryte elementy** oznaczone jako [HIDDEN]

### Dodatkowe możliwości:
- 📄 Ekstraktuje tylko główną treść (bez menu/sidebar/footer)
- 📊 Generuje raport SEO z rekomendacjami
- 🔄 Batch processing ~100 stron
- ⏱️ Rate limiting (aby nie przeciążać serwera)
- 📈 Statystyki (długość title/description, missing elements)

## 📦 Instalacja

### 1. Zainstaluj Python (jeśli nie masz)
```bash
# Windows: Pobierz z python.org
# Linux/Mac: Python jest zwykle zainstalowany
```

### 2. Zainstaluj wymagane biblioteki
```bash
pip install -r requirements.txt
```

Lub ręcznie:
```bash
pip install requests beautifulsoup4 readability-lxml markdownify lxml
```

## 🚀 Użycie

### Sposób 1: Pojedynczy URL
```bash
python html_to_markdown_seo.py --url https://customercentric.pl/szkolenia/
```

### Sposób 2: Lista URLs z pliku (REKOMENDOWANE dla ~100 stron)
```bash
python html_to_markdown_seo.py --file urls.txt
```

### Sposób 3: Z dodatkowymi opcjami
```bash
python html_to_markdown_seo.py \
  --file urls.txt \
  --output moje_markdown \
  --delay 2.0
```

## ⚙️ Parametry

| Parametr | Skrót | Opis | Domyślnie |
|----------|-------|------|-----------|
| `--url` | `-u` | Pojedynczy URL do konwersji | - |
| `--file` | `-f` | Plik z listą URLs (jeden na linię) | - |
| `--output` | `-o` | Katalog na pliki wyjściowe | `markdown_output` |
| `--delay` | `-d` | Opóźnienie między requestami (sek) | `1.0` |

## 📁 Format pliku URLs

Plik `urls.txt` (jeden URL na linię):
```
# Komentarze zaczynające się od # są ignorowane
https://customercentric.pl/
https://customercentric.pl/szkolenia/
https://customercentric.pl/consulting/
# https://customercentric.pl/tymczasowo-wylaczone/
```

## 📤 Output

### Struktura katalogu wyjściowego:
```
markdown_output/
├── _SEO_REPORT.md          # Raport z analizy
├── index.md                 # Strona główna
├── szkolenia.md            # Strona szkoleń
├── consulting.md           # Strona consulting
└── ...
```

### Format pliku Markdown:

```markdown
# 📊 SEO Metadata Analysis

**URL:** https://customercentric.pl/szkolenia/
**Date Analyzed:** 2025-11-05 14:30:00

## 📄 Basic SEO Elements

**Title Tag:** Szkolenia sprzedażowe | CustomerCentric Selling
- Length: 47 characters

**Meta Description:** Profesjonalne szkolenia z zakresu...
- Length: 155 characters

**Canonical URL:** https://customercentric.pl/szkolenia/

## 🌐 Open Graph Tags

- **og:title:** Szkolenia sprzedażowe
- **og:description:** Profesjonalne szkolenia...
- **og:image:** https://...

## 🏷️ Schema.org Structured Data

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  ...
}
```

---

# 📝 Main Content

## Główny nagłówek

Treść strony z zachowanymi:
- Nagłówkami H1-H6
- [IMAGE: Alt: "Logo firmy" | Title: "Nasze logo" | Src: https://...]
- [Linkowane teksty](url) [INTERNAL/EXTERNAL]
- [HIDDEN] Elementy ukryte przez CSS
```

### Raport SEO (_SEO_REPORT.md):

Program automatycznie generuje raport zawierający:
- 📊 Statystyki (średnia długość title/description)
- ⚠️ Rekomendacje (zbyt długie/krótkie elementy)
- 🔍 Brakujące elementy (canonical, OG tags, schema)
- 📋 Tabelę ze wszystkimi przeanalizowanymi stronami

## 🎯 Workflow dla analizy SEO

### Krok 1: Przygotuj listę URLs
```bash
# Edytuj urls.txt i dodaj wszystkie ~100 stron
nano urls.txt
```

### Krok 2: Uruchom konwersję
```bash
python html_to_markdown_seo.py --file urls.txt --delay 1.5
```

### Krok 3: Sprawdź raport
```bash
# Otwórz _SEO_REPORT.md
cat markdown_output/_SEO_REPORT.md
```

### Krok 4: Wyślij do ChatGPT/Claude

#### Opcja A: Pojedyncze pliki
Skopiuj zawartość wybranych plików `.md` i wklej do ChatGPT z promptem:
```
Przeanalizuj te 3 strony pod kątem spójności stylu pisania, 
struktury nagłówków i formatowania. Zaproponuj ujednolicenie.

[wklej zawartość 3 plików .md]
```

#### Opcja B: Batch analysis
Użyj ChatGPT/Claude z długim kontekstem (np. Claude 3.5 Sonnet):
```
Przeanalizuj wszystkie poniższe strony z mojej witryny:
1. Sprawdź spójność tonu komunikacji
2. Sprawdź hierarchię nagłówków (H1-H6)
3. Sprawdź długość Title i Meta Description
4. Zaproponuj ujednolicenie stylu dla wszystkich stron

[wklej zawartość wielu plików .md]
```

#### Opcja C: Analiza raportu
```
Oto raport SEO z mojej witryny. Przeanalizuj i zaproponuj 
plan działania do poprawy:

[wklej _SEO_REPORT.md]
```

## 🔍 Przykładowe prompty do AI

### 1. Analiza spójności stylu
```
Przeanalizuj te strony pod kątem:
- Ton komunikacji (formalny vs. przyjacielski)
- Długość zdań i akapitów
- Używanie pierwszej/drugiej/trzeciej osoby
- Terminologia (konsekwentne użycie branżowych terminów)

Zaproponuj guidelines dla przyszłych treści.
```

### 2. Optymalizacja SEO
```
Na podstawie tych stron Markdown:
1. Które Title Tags wymagają poprawy?
2. Które Meta Descriptions są za krótkie/długie?
3. Czy struktura H1-H6 jest logiczna?
4. Czy Alt texty obrazków są opisowe?
5. Zaproponuj улучшenia.
```

### 3. Analiza struktury treści
```
Porównaj strukturę tych stron:
- Czy wszystkie mają podobną hierarchię?
- Które sekcje się powtarzają?
- Które strony są odstające?
- Zaproponuj standardowy template.
```

## ⚠️ Uwagi i ograniczenia

### Co działa dobrze:
✅ Statyczna treść HTML  
✅ Meta tags w `<head>`  
✅ Obrazki i linki  
✅ Schema.org w JSON-LD  
✅ Podstawowe ukryte elementy (display:none)

### Ograniczenia:
❌ **JavaScript-rendered content**: Treść ładowana przez JS nie będzie widoczna
   - Rozwiązanie: Użyj Selenium/Playwright dla stron SPA
   
❌ **Dynamiczne zmiany CSS**: Skomplikowane media queries mogą nie być wykryte
   
❌ **Interaktywne elementy**: Formularze, buttony - zachowany tylko tekst
   
❌ **Pozycjonowanie CSS**: Grid/Flexbox - kolejność może się różnić od wizualnej

### Jeśli Twoja strona używa dużo JavaScript:

Zamiast tego programu użyj:
```bash
# Opcja 1: Selenium (renderuje JS)
pip install selenium webdriver-manager

# Opcja 2: Playwright (szybszy)
pip install playwright
playwright install
```

## 🛠️ Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'readability'"
```bash
pip install readability-lxml
```

### Problem: "SSL Certificate Error"
```bash
# Dodaj do kodu w __init__:
self.session.verify = False  # TYLKO dla testów lokalnych!
```

### Problem: Program pobiera menu/footer zamiast treści
```python
# readability-lxml czasem się myli, możesz:
# 1. Sprawdzić HTML strony i znaleźć main content selector
# 2. Użyć custom selectora BeautifulSoup:
main_content = soup.find('article') or soup.find('main') or soup.find(class_='content')
```

### Problem: Za wolno (100 stron = 100 sekund)
```bash
# Zmniejsz delay (ostrożnie z rate limiting!)
python html_to_markdown_seo.py --file urls.txt --delay 0.5
```

## 📊 Przykładowe rezultaty

Dla ~100 stron możesz oczekiwać:
- ⏱️ Czas: ~2-3 minuty (z delay=1.0)
- 💾 Rozmiar: 5-50 MB plików MD (zależy od treści)
- 📄 Output: 100 plików .md + 1 raport

## 🔐 Bezpieczeństwo

- Program nie zapisuje żadnych danych poza lokalnymi plikami MD
- Nie wysyła danych do zewnętrznych serwisów
- Rate limiting chroni przed przeciążeniem serwera
- User-Agent identyfikuje program jako "SEO-Analyzer"

## 📝 Licencja

Ten kod jest dostarczony "as-is" do użytku osobistego/komercyjnego.

## 🆘 Potrzebujesz pomocy?

Jeśli masz pytania lub napotkasz problemy:
1. Sprawdź sekcję "Troubleshooting" powyżej
2. Uruchom z pojedynczym URL do testów: `--url https://example.com`
3. Sprawdź logi błędów w konsoli

## 🚀 Następne kroki po konwersji

1. **Przejrzyj _SEO_REPORT.md** - znajdziesz tam quick wins
2. **Wybierz 5-10 reprezentatywnych stron** do analizy przez AI
3. **Stwórz guidelines** na podstawie feedbacku AI
4. **Zastosuj zmiany** na stronie WordPress/Elementor
5. **Powtórz analizę** po zmianach dla porównania

Powodzenia w optymalizacji SEO! 🎯
