#!/usr/bin/env python3
"""
Markdown Analyzer - analizuje już wygenerowane pliki .md
Użyteczne do szybkiego sprawdzenia statystyk bez ponownego pobierania stron
"""

import os
import re
from collections import Counter
import argparse


def analyze_markdown_file(filepath):
    """Analizuje pojedynczy plik markdown"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Ekstraktuj podstawowe info
    title_match = re.search(r'\*\*Title Tag:\*\* (.+?)(?:\n|-)', content)
    title = title_match.group(1).strip() if title_match else ""
    
    desc_match = re.search(r'\*\*Meta Description:\*\* (.+?)(?:\n|- Length)', content, re.DOTALL)
    description = desc_match.group(1).strip() if desc_match else ""
    
    url_match = re.search(r'\*\*URL:\*\* (.+)', content)
    url = url_match.group(1).strip() if url_match else ""
    
    # Policz nagłówki
    headings = {
        'H1': len(re.findall(r'^# [^#]', content, re.MULTILINE)),
        'H2': len(re.findall(r'^## [^#]', content, re.MULTILINE)),
        'H3': len(re.findall(r'^### [^#]', content, re.MULTILINE)),
        'H4': len(re.findall(r'^#### [^#]', content, re.MULTILINE)),
        'H5': len(re.findall(r'^##### [^#]', content, re.MULTILINE)),
        'H6': len(re.findall(r'^###### [^#]', content, re.MULTILINE)),
    }
    
    # Policz obrazki
    images = len(re.findall(r'\[IMAGE:', content))
    images_with_alt = len(re.findall(r'\[IMAGE: Alt:', content))
    
    # Policz linki
    internal_links = len(re.findall(r'\[INTERNAL\]', content))
    external_links = len(re.findall(r'\[EXTERNAL\]', content))
    
    # Ukryte elementy
    hidden_elements = len(re.findall(r'\[HIDDEN\]', content))
    
    # Długość treści głównej (po "Main Content")
    main_content_match = re.search(r'# 📝 Main Content\s+(.+)', content, re.DOTALL)
    main_content = main_content_match.group(1) if main_content_match else ""
    word_count = len(main_content.split())
    
    # Sprawdź obecność elementów SEO
    has_canonical = bool(re.search(r'\*\*Canonical URL:\*\*', content))
    has_og = bool(re.search(r'## 🌐 Open Graph Tags', content))
    has_twitter = bool(re.search(r'## 🐦 Twitter Card Tags', content))
    has_schema = bool(re.search(r'## 🏷️ Schema\.org', content))
    has_hreflang = bool(re.search(r'## 🌍 Hreflang Tags', content))
    
    return {
        'filename': os.path.basename(filepath),
        'url': url,
        'title': title,
        'title_length': len(title),
        'description': description,
        'desc_length': len(description),
        'headings': headings,
        'total_headings': sum(headings.values()),
        'images': images,
        'images_with_alt': images_with_alt,
        'internal_links': internal_links,
        'external_links': external_links,
        'total_links': internal_links + external_links,
        'hidden_elements': hidden_elements,
        'word_count': word_count,
        'has_canonical': has_canonical,
        'has_og': has_og,
        'has_twitter': has_twitter,
        'has_schema': has_schema,
        'has_hreflang': has_hreflang,
    }


def generate_report(markdown_dir):
    """Generuje raport z analizy plików markdown"""
    
    # Znajdź wszystkie pliki .md (oprócz raportu)
    md_files = [
        f for f in os.listdir(markdown_dir)
        if f.endswith('.md') and not f.startswith('_')
    ]
    
    if not md_files:
        print(f"❌ Nie znaleziono plików .md w {markdown_dir}")
        return
    
    print(f"📊 Analizuję {len(md_files)} plików...\n")
    
    # Analizuj wszystkie pliki
    results = []
    for filename in md_files:
        filepath = os.path.join(markdown_dir, filename)
        result = analyze_markdown_file(filepath)
        results.append(result)
    
    # Statystyki zagregowane
    print("=" * 80)
    print("📈 ZAGREGOWANE STATYSTYKI")
    print("=" * 80)
    print()
    
    total_pages = len(results)
    avg_title = sum(r['title_length'] for r in results) / total_pages
    avg_desc = sum(r['desc_length'] for r in results) / total_pages
    avg_words = sum(r['word_count'] for r in results) / total_pages
    avg_headings = sum(r['total_headings'] for r in results) / total_pages
    avg_images = sum(r['images'] for r in results) / total_pages
    avg_links = sum(r['total_links'] for r in results) / total_pages
    
    print(f"Liczba stron: {total_pages}")
    print()
    print("Średnie wartości:")
    print(f"  • Title length: {avg_title:.0f} znaków")
    print(f"  • Meta description: {avg_desc:.0f} znaków")
    print(f"  • Liczba słów: {avg_words:.0f}")
    print(f"  • Nagłówki: {avg_headings:.1f}")
    print(f"  • Obrazki: {avg_images:.1f}")
    print(f"  • Linki: {avg_links:.1f}")
    print()
    
    # Rozkład nagłówków
    print("Rozkład nagłówków:")
    total_h = {f'H{i}': 0 for i in range(1, 7)}
    for result in results:
        for h, count in result['headings'].items():
            total_h[h] += count
    
    for h, count in total_h.items():
        avg_per_page = count / total_pages
        print(f"  • {h}: {count} total ({avg_per_page:.1f} na stronę)")
    print()
    
    # Elementy SEO
    with_canonical = sum(1 for r in results if r['has_canonical'])
    with_og = sum(1 for r in results if r['has_og'])
    with_twitter = sum(1 for r in results if r['has_twitter'])
    with_schema = sum(1 for r in results if r['has_schema'])
    with_hreflang = sum(1 for r in results if r['has_hreflang'])
    
    print("Pokrycie elementów SEO:")
    print(f"  • Canonical: {with_canonical}/{total_pages} ({with_canonical/total_pages*100:.0f}%)")
    print(f"  • Open Graph: {with_og}/{total_pages} ({with_og/total_pages*100:.0f}%)")
    print(f"  • Twitter Cards: {with_twitter}/{total_pages} ({with_twitter/total_pages*100:.0f}%)")
    print(f"  • Schema.org: {with_schema}/{total_pages} ({with_schema/total_pages*100:.0f}%)")
    print(f"  • Hreflang: {with_hreflang}/{total_pages} ({with_hreflang/total_pages*100:.0f}%)")
    print()
    
    # Obrazki z ALT
    total_images = sum(r['images'] for r in results)
    images_with_alt = sum(r['images_with_alt'] for r in results)
    if total_images > 0:
        alt_percentage = images_with_alt / total_images * 100
        print(f"Obrazki z ALT text: {images_with_alt}/{total_images} ({alt_percentage:.0f}%)")
        print()
    
    # Ukryte elementy
    total_hidden = sum(r['hidden_elements'] for r in results)
    pages_with_hidden = sum(1 for r in results if r['hidden_elements'] > 0)
    if total_hidden > 0:
        print(f"⚠️  Ukryte elementy znalezione: {total_hidden} na {pages_with_hidden} stronach")
        print()
    
    # Problemy
    print("=" * 80)
    print("⚠️  POTENCJALNE PROBLEMY")
    print("=" * 80)
    print()
    
    # Title za długi/krótki
    long_titles = [r for r in results if r['title_length'] > 60]
    short_titles = [r for r in results if r['title_length'] < 30]
    
    if long_titles:
        print(f"Title za długi (>60 znaków): {len(long_titles)} stron")
        for r in long_titles[:3]:
            print(f"  • {r['title'][:50]}... ({r['title_length']} znaków)")
        if len(long_titles) > 3:
            print(f"  ... i {len(long_titles)-3} więcej")
        print()
    
    if short_titles:
        print(f"Title za krótki (<30 znaków): {len(short_titles)} stron")
        for r in short_titles[:3]:
            print(f"  • {r['title']} ({r['title_length']} znaków)")
        if len(short_titles) > 3:
            print(f"  ... i {len(short_titles)-3} więcej")
        print()
    
    # Description za długi/krótki
    long_desc = [r for r in results if r['desc_length'] > 160]
    short_desc = [r for r in results if r['desc_length'] < 120]
    
    if long_desc:
        print(f"Meta Description za długi (>160 znaków): {len(long_desc)} stron")
        for r in long_desc[:3]:
            print(f"  • {r['filename']} ({r['desc_length']} znaków)")
        if len(long_desc) > 3:
            print(f"  ... i {len(long_desc)-3} więcej")
        print()
    
    if short_desc:
        print(f"Meta Description za krótki (<120 znaków): {len(short_desc)} stron")
        for r in short_desc[:3]:
            print(f"  • {r['filename']} ({r['desc_length']} znaków)")
        if len(short_desc) > 3:
            print(f"  ... i {len(short_desc)-3} więcej")
        print()
    
    # Brak H1
    no_h1 = [r for r in results if r['headings']['H1'] == 0]
    multiple_h1 = [r for r in results if r['headings']['H1'] > 1]
    
    if no_h1:
        print(f"⚠️  Brak H1: {len(no_h1)} stron")
        for r in no_h1[:5]:
            print(f"  • {r['filename']}")
        print()
    
    if multiple_h1:
        print(f"⚠️  Więcej niż jeden H1: {len(multiple_h1)} stron")
        for r in multiple_h1[:5]:
            print(f"  • {r['filename']} ({r['headings']['H1']} x H1)")
        print()
    
    # Brak obrazków ALT
    images_no_alt = [r for r in results if r['images'] > 0 and r['images_with_alt'] < r['images']]
    if images_no_alt:
        print(f"Obrazki bez ALT: {len(images_no_alt)} stron")
        for r in images_no_alt[:5]:
            missing = r['images'] - r['images_with_alt']
            print(f"  • {r['filename']} ({missing}/{r['images']} bez ALT)")
        print()
    
    # Ranking stron według długości
    print("=" * 80)
    print("📋 RANKING STRON")
    print("=" * 80)
    print()
    
    print("Top 10 najdłuższych stron (liczba słów):")
    sorted_by_words = sorted(results, key=lambda x: x['word_count'], reverse=True)
    for i, r in enumerate(sorted_by_words[:10], 1):
        print(f"  {i}. {r['filename']}: {r['word_count']} słów")
    print()
    
    print("Top 10 stron z największą liczbą linków:")
    sorted_by_links = sorted(results, key=lambda x: x['total_links'], reverse=True)
    for i, r in enumerate(sorted_by_links[:10], 1):
        print(f"  {i}. {r['filename']}: {r['total_links']} linków ({r['internal_links']} int / {r['external_links']} ext)")
    print()
    
    print("=" * 80)
    print("✅ Analiza zakończona!")
    print("=" * 80)


def main():
    parser = argparse.ArgumentParser(
        description='Analizuje już wygenerowane pliki Markdown'
    )
    parser.add_argument(
        '-d', '--directory',
        default='markdown_output',
        help='Katalog z plikami .md (domyślnie: markdown_output)'
    )
    
    args = parser.parse_args()
    
    if not os.path.exists(args.directory):
        print(f"❌ Katalog {args.directory} nie istnieje!")
        print(f"💡 Najpierw uruchom: python html_to_markdown_seo.py --file urls.txt")
        return
    
    generate_report(args.directory)


if __name__ == '__main__':
    main()
