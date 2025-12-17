#!/usr/bin/env python3
"""
HTML to Markdown Converter with SEO Analysis
Konwertuje strony HTML na Markdown z zachowaniem wszystkich elementów SEO
"""

import requests
from bs4 import BeautifulSoup
from readability import Document
import markdownify
import json
import time
import os
from urllib.parse import urljoin, urlparse
from datetime import datetime
import re


class SEOMarkdownConverter:
    """Konwerter HTML do Markdown z analizą SEO"""
    
    def __init__(self, output_dir="markdown_output", delay=1.0):
        """
        Args:
            output_dir: katalog na pliki wyjściowe
            delay: opóźnienie między requestami (w sekundach)
        """
        self.output_dir = output_dir
        self.delay = delay
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (compatible; SEO-Analyzer/1.0)'
        })
        
        # Utwórz katalog wyjściowy
        os.makedirs(output_dir, exist_ok=True)
    
    def fetch_html(self, url):
        """Pobiera HTML ze strony"""
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            return response.text, response.url  # zwraca też final URL (po redirectach)
        except Exception as e:
            print(f"❌ Błąd pobierania {url}: {e}")
            return None, None
    
    def extract_metadata(self, soup, url):
        """Ekstraktuje metadata SEO z <head>"""
        metadata = {
            'url': url,
            'title': '',
            'meta_description': '',
            'canonical': '',
            'og_tags': {},
            'twitter_tags': {},
            'schema_org': [],
            'hreflang': [],
            'robots': ''
        }
        
        # Title
        title_tag = soup.find('title')
        if title_tag:
            metadata['title'] = title_tag.get_text(strip=True)
        
        # Meta tags
        for meta in soup.find_all('meta'):
            # Meta description
            if meta.get('name', '').lower() == 'description':
                metadata['meta_description'] = meta.get('content', '')
            
            # Robots
            if meta.get('name', '').lower() == 'robots':
                metadata['robots'] = meta.get('content', '')
            
            # Open Graph
            if meta.get('property', '').startswith('og:'):
                prop = meta.get('property', '')
                metadata['og_tags'][prop] = meta.get('content', '')
            
            # Twitter Cards
            if meta.get('name', '').startswith('twitter:'):
                prop = meta.get('name', '')
                metadata['twitter_tags'][prop] = meta.get('content', '')
        
        # Canonical
        canonical = soup.find('link', {'rel': 'canonical'})
        if canonical:
            metadata['canonical'] = canonical.get('href', '')
        
        # Hreflang
        for link in soup.find_all('link', {'rel': 'alternate'}):
            if link.get('hreflang'):
                metadata['hreflang'].append({
                    'hreflang': link.get('hreflang'),
                    'href': link.get('href', '')
                })
        
        # Schema.org (JSON-LD)
        for script in soup.find_all('script', {'type': 'application/ld+json'}):
            try:
                schema_data = json.loads(script.string)
                metadata['schema_org'].append(schema_data)
            except:
                pass
        
        return metadata
    
    def extract_main_content(self, html):
        """Ekstraktuje główną treść strony (bez menu, sidebar, footer)"""
        doc = Document(html)
        return doc.summary()
    
    def check_hidden_elements(self, element):
        """Sprawdza czy element jest ukryty"""
        style = element.get('style', '')
        classes = element.get('class', [])
        
        # Sprawdź inline style
        if 'display:none' in style.replace(' ', '') or 'display: none' in style:
            return True
        if 'visibility:hidden' in style.replace(' ', '') or 'visibility: hidden' in style:
            return True
        
        # Sprawdź klasy sugerujące ukrycie
        hidden_classes = ['hidden', 'hide', 'd-none', 'invisible']
        if any(hc in str(classes).lower() for hc in hidden_classes):
            return True
        
        return False
    
    def convert_to_markdown(self, content_html, base_url):
        """Konwertuje HTML na Markdown z SEO-elementami"""
        soup = BeautifulSoup(content_html, 'html.parser')
        
        # Oznacz ukryte elementy
        for element in soup.find_all(True):
            if self.check_hidden_elements(element):
                element.insert(0, '[HIDDEN] ')
        
        # Dodaj informacje o obrazkach
        for img in soup.find_all('img'):
            alt = img.get('alt', '')
            title = img.get('title', '')
            src = img.get('src', '')
            
            # Pełny URL obrazka
            if src and not src.startswith('http'):
                src = urljoin(base_url, src)
            
            # Twórz lepszy opis w markdown
            img_info = []
            if alt:
                img_info.append(f'Alt: "{alt}"')
            if title:
                img_info.append(f'Title: "{title}"')
            if src:
                img_info.append(f'Src: {src}')
            
            # Zastąp img tagiem z pełnymi informacjami
            if img_info:
                img.replace_with(soup.new_string(f"\n\n[IMAGE: {' | '.join(img_info)}]\n\n"))
        
        # Konwertuj linki z dodatkowymi informacjami
        for link in soup.find_all('a'):
            href = link.get('href', '')
            title = link.get('title', '')
            text = link.get_text(strip=True)
            
            # Pełny URL
            if href and not href.startswith('http') and not href.startswith('#'):
                href = urljoin(base_url, href)
            
            # Oznacz typ linku
            link_type = 'INTERNAL' if base_url and href.startswith(base_url) else 'EXTERNAL'
            
            link_text = f"{text}"
            if title:
                link_text += f' (Title: "{title}")'
            link_text += f" [{link_type}]"
            
            link['href'] = href
            link.string = link_text
        
        # Konwersja na Markdown
        markdown = markdownify.markdownify(
            str(soup),
            heading_style="ATX",
            bullets="-",
            strong_em_symbol="**",
            strip=['script', 'style']
        )
        
        return markdown
    
    def format_metadata_markdown(self, metadata):
        """Formatuje metadata jako Markdown"""
        lines = [
            "# 📊 SEO Metadata Analysis",
            "",
            f"**URL:** {metadata['url']}",
            f"**Date Analyzed:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "## 📄 Basic SEO Elements",
            "",
            f"**Title Tag:** {metadata['title']}",
            f"- Length: {len(metadata['title'])} characters",
            "",
            f"**Meta Description:** {metadata['meta_description']}",
            f"- Length: {len(metadata['meta_description'])} characters",
            "",
        ]
        
        # Canonical
        if metadata['canonical']:
            lines.extend([
                f"**Canonical URL:** {metadata['canonical']}",
                ""
            ])
        
        # Robots
        if metadata['robots']:
            lines.extend([
                f"**Robots:** {metadata['robots']}",
                ""
            ])
        
        # Open Graph
        if metadata['og_tags']:
            lines.extend([
                "## 🌐 Open Graph Tags",
                ""
            ])
            for key, value in metadata['og_tags'].items():
                lines.append(f"- **{key}:** {value}")
            lines.append("")
        
        # Twitter Cards
        if metadata['twitter_tags']:
            lines.extend([
                "## 🐦 Twitter Card Tags",
                ""
            ])
            for key, value in metadata['twitter_tags'].items():
                lines.append(f"- **{key}:** {value}")
            lines.append("")
        
        # Hreflang
        if metadata['hreflang']:
            lines.extend([
                "## 🌍 Hreflang Tags",
                ""
            ])
            for hreflang in metadata['hreflang']:
                lines.append(f"- **{hreflang['hreflang']}:** {hreflang['href']}")
            lines.append("")
        
        # Schema.org
        if metadata['schema_org']:
            lines.extend([
                "## 🏷️ Schema.org Structured Data",
                "",
                "```json"
            ])
            lines.append(json.dumps(metadata['schema_org'], indent=2, ensure_ascii=False))
            lines.extend([
                "```",
                ""
            ])
        
        lines.append("---")
        lines.append("")
        
        return "\n".join(lines)
    
    def convert_url(self, url):
        """Konwertuje pojedynczy URL na Markdown"""
        print(f"🔄 Przetwarzam: {url}")
        
        # Pobierz HTML
        html, final_url = self.fetch_html(url)
        if not html:
            return None
        
        soup = BeautifulSoup(html, 'html.parser')
        
        # Ekstraktuj metadata
        metadata = self.extract_metadata(soup, final_url)
        
        # Ekstraktuj główną treść
        main_content_html = self.extract_main_content(html)
        
        # Konwertuj na Markdown
        content_markdown = self.convert_to_markdown(main_content_html, final_url)
        
        # Połącz metadata i treść
        full_markdown = self.format_metadata_markdown(metadata) + "\n\n# 📝 Main Content\n\n" + content_markdown
        
        # Nazwa pliku
        parsed_url = urlparse(final_url)
        filename = parsed_url.path.strip('/').replace('/', '_') or 'index'
        filename = re.sub(r'[^\w\-_.]', '_', filename)
        if not filename.endswith('.md'):
            filename += '.md'
        
        # Zapisz
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(full_markdown)
        
        print(f"✅ Zapisano: {filepath}")
        
        # Zwróć podstawowe statystyki
        return {
            'url': url,
            'final_url': final_url,
            'filepath': filepath,
            'title': metadata['title'],
            'title_length': len(metadata['title']),
            'meta_desc_length': len(metadata['meta_description']),
            'has_canonical': bool(metadata['canonical']),
            'has_og': bool(metadata['og_tags']),
            'has_schema': bool(metadata['schema_org'])
        }
    
    def convert_batch(self, urls):
        """Konwertuje listę URLs"""
        results = []
        total = len(urls)
        
        print(f"\n🚀 Rozpoczynam konwersję {total} stron...\n")
        
        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{total}]")
            result = self.convert_url(url)
            
            if result:
                results.append(result)
            
            # Rate limiting
            if i < total:
                time.sleep(self.delay)
        
        # Zapisz raport
        self.save_report(results)
        
        return results
    
    def save_report(self, results):
        """Zapisuje raport z analizy"""
        report_path = os.path.join(self.output_dir, '_SEO_REPORT.md')
        
        lines = [
            "# 📊 SEO Analysis Report",
            "",
            f"**Date:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"**Total Pages Analyzed:** {len(results)}",
            "",
            "## Summary Statistics",
            "",
        ]
        
        # Statystyki
        avg_title = sum(r['title_length'] for r in results) / len(results) if results else 0
        avg_desc = sum(r['meta_desc_length'] for r in results) / len(results) if results else 0
        with_canonical = sum(1 for r in results if r['has_canonical'])
        with_og = sum(1 for r in results if r['has_og'])
        with_schema = sum(1 for r in results if r['has_schema'])
        
        lines.extend([
            f"- **Average Title Length:** {avg_title:.0f} characters",
            f"- **Average Meta Description Length:** {avg_desc:.0f} characters",
            f"- **Pages with Canonical:** {with_canonical}/{len(results)}",
            f"- **Pages with Open Graph:** {with_og}/{len(results)}",
            f"- **Pages with Schema.org:** {with_schema}/{len(results)}",
            "",
            "## Pages Analyzed",
            "",
            "| # | Page Title | Title Length | Meta Desc Length | File |",
            "|---|------------|--------------|------------------|------|"
        ])
        
        for i, result in enumerate(results, 1):
            title = result['title'][:50] + '...' if len(result['title']) > 50 else result['title']
            filename = os.path.basename(result['filepath'])
            lines.append(
                f"| {i} | {title} | {result['title_length']} | {result['meta_desc_length']} | {filename} |"
            )
        
        lines.extend([
            "",
            "## Recommendations",
            "",
            "### Title Tags",
        ])
        
        # Rekomendacje dla title
        long_titles = [r for r in results if r['title_length'] > 60]
        short_titles = [r for r in results if r['title_length'] < 30]
        
        if long_titles:
            lines.append("\n**⚠️ Too Long (>60 chars):**")
            for r in long_titles[:5]:
                lines.append(f"- {r['title']} ({r['title_length']} chars) - {r['url']}")
        
        if short_titles:
            lines.append("\n**⚠️ Too Short (<30 chars):**")
            for r in short_titles[:5]:
                lines.append(f"- {r['title']} ({r['title_length']} chars) - {r['url']}")
        
        lines.extend([
            "",
            "### Meta Descriptions",
        ])
        
        # Rekomendacje dla description
        long_descs = [r for r in results if r['meta_desc_length'] > 160]
        short_descs = [r for r in results if r['meta_desc_length'] < 120]
        
        if long_descs:
            lines.append("\n**⚠️ Too Long (>160 chars):**")
            for r in long_descs[:5]:
                lines.append(f"- {r['url']} ({r['meta_desc_length']} chars)")
        
        if short_descs:
            lines.append("\n**⚠️ Too Short (<120 chars):**")
            for r in short_descs[:5]:
                lines.append(f"- {r['url']} ({r['meta_desc_length']} chars)")
        
        # Missing elements
        missing_canonical = [r for r in results if not r['has_canonical']]
        missing_og = [r for r in results if not r['has_og']]
        missing_schema = [r for r in results if not r['has_schema']]
        
        if missing_canonical or missing_og or missing_schema:
            lines.extend([
                "",
                "### Missing Elements",
                ""
            ])
            
            if missing_canonical:
                lines.append(f"\n**Missing Canonical ({len(missing_canonical)} pages):**")
                for r in missing_canonical[:5]:
                    lines.append(f"- {r['url']}")
            
            if missing_og:
                lines.append(f"\n**Missing Open Graph ({len(missing_og)} pages):**")
                for r in missing_og[:5]:
                    lines.append(f"- {r['url']}")
            
            if missing_schema:
                lines.append(f"\n**Missing Schema.org ({len(missing_schema)} pages):**")
                for r in missing_schema[:5]:
                    lines.append(f"- {r['url']}")
        
        # Zapisz raport
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines))
        
        print(f"\n📊 Raport zapisany: {report_path}")


def main():
    """Główna funkcja"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description='Konwertuje strony HTML na Markdown z analizą SEO'
    )
    parser.add_argument(
        '-u', '--url',
        help='Pojedynczy URL do konwersji'
    )
    parser.add_argument(
        '-f', '--file',
        help='Plik z listą URLs (jeden URL na linię)'
    )
    parser.add_argument(
        '-o', '--output',
        default='markdown_output',
        help='Katalog wyjściowy (domyślnie: markdown_output)'
    )
    parser.add_argument(
        '-d', '--delay',
        type=float,
        default=1.0,
        help='Opóźnienie między requestami w sekundach (domyślnie: 1.0)'
    )
    
    args = parser.parse_args()
    
    # Sprawdź argumenty
    if not args.url and not args.file:
        parser.error("Wymagany jest --url lub --file")
    
    # Utwórz konwerter
    converter = SEOMarkdownConverter(
        output_dir=args.output,
        delay=args.delay
    )
    
    # Konwertuj
    if args.url:
        converter.convert_url(args.url)
    elif args.file:
        with open(args.file, 'r', encoding='utf-8') as f:
            urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        converter.convert_batch(urls)
    
    print("\n✅ Konwersja zakończona!")


if __name__ == '__main__':
    main()
