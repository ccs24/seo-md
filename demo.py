#!/usr/bin/env python3
"""
Quick Demo - szybki test konwertera na jednej stronie
"""

from html_to_markdown_seo import SEOMarkdownConverter

# URL do testów (zmień na swój)
TEST_URL = "https://customercentric.pl/"

print("=" * 60)
print("🚀 DEMO: HTML to Markdown SEO Converter")
print("=" * 60)
print()

# Utwórz konwerter
converter = SEOMarkdownConverter(
    output_dir="demo_output",
    delay=1.0
)

# Konwertuj jeden URL
print(f"Testuję na: {TEST_URL}\n")
result = converter.convert_url(TEST_URL)

if result:
    print("\n" + "=" * 60)
    print("✅ SUKCES!")
    print("=" * 60)
    print(f"\nZnajdź wyniki w katalogu: demo_output/")
    print(f"- Plik markdown: {result['filepath']}")
    print(f"\nPodstawowe statystyki:")
    print(f"  Title: {result['title']}")
    print(f"  Title length: {result['title_length']} znaków")
    print(f"  Meta desc length: {result['meta_desc_length']} znaków")
    print(f"  Has canonical: {'✅' if result['has_canonical'] else '❌'}")
    print(f"  Has Open Graph: {'✅' if result['has_og'] else '❌'}")
    print(f"  Has Schema.org: {'✅' if result['has_schema'] else '❌'}")
    print()
    print("💡 Następny krok:")
    print("   python html_to_markdown_seo.py --file urls.txt")
    print()
else:
    print("\n❌ Błąd podczas konwersji. Sprawdź URL i połączenie.")
