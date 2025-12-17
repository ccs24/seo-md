# ⚡ Quick Start - 5 minut do pierwszego rezultatu

## 1️⃣ Instalacja (1 minuta)

```bash
pip install -r requirements.txt
```

## 2️⃣ Test na jednej stronie (1 minuta)

```bash
# Edytuj demo.py i zmień TEST_URL na swoją stronę
python demo.py
```

Sprawdź wynik w `demo_output/`

## 3️⃣ Przygotuj listę stron (2 minuty)

### Opcja A: Ręcznie
Edytuj `urls.txt` i dodaj swoje URLe

### Opcja B: Z sitemap (automatycznie)
```bash
python sitemap_to_urls.py https://customercentric.pl/sitemap.xml
```

## 4️⃣ Konwersja wszystkich stron (1 minuta)

```bash
python html_to_markdown_seo.py --file urls.txt
```

## 5️⃣ Sprawdź rezultaty

```bash
# Zobacz raport SEO
cat markdown_output/_SEO_REPORT.md

# Lub szczegółową analizę
python analyze_markdown.py
```

## 📤 Co dalej?

1. **Otwórz kilka plików .md** - zobacz jak wyglądają
2. **Przeczytaj _SEO_REPORT.md** - znajdziesz tam quick wins
3. **Wybierz 5-10 stron** do głębszej analizy
4. **Skopiuj do ChatGPT/Claude** z promptem:

```
Przeanalizuj te strony pod kątem:
1. Spójności stylu pisania (ton, język, terminologia)
2. Struktury nagłówków H1-H6
3. Długości Title i Meta Description
4. Formatowania (pogrubienia, listy)

Zaproponuj konkretne zmiany dla ujednolicenia.

[wklej 5-10 plików .md]
```

## 🆘 Problemy?

- **Błąd instalacji?** → Sprawdź czy masz Python 3.7+
- **Nie pobiera treści?** → Sprawdź czy strona nie wymaga JS (zobacz README.md)
- **Za wolno?** → Zmniejsz `--delay 0.5`

## 📚 Więcej info

- `README.md` - pełna dokumentacja
- `demo.py` - szybki test
- `analyze_markdown.py` - analiza wyników
- `sitemap_to_urls.py` - pobieranie z sitemap

---

**Gotowe w 5 minut!** 🚀
