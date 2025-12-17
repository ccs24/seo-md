#!/usr/bin/env python3
"""
Sitemap to URLs converter
Ekstraktuje listę URLs z sitemap.xml do pliku tekstowego
"""

import requests
import xml.etree.ElementTree as ET
import argparse


def extract_urls_from_sitemap(sitemap_url, output_file='urls.txt'):
    """
    Pobiera sitemap i ekstraktuje wszystkie URLs
    
    Args:
        sitemap_url: URL do sitemap.xml
        output_file: Plik wyjściowy z listą URLs
    """
    print(f"🔄 Pobieram sitemap: {sitemap_url}")
    
    try:
        response = requests.get(sitemap_url, timeout=30)
        response.raise_for_status()
        
        # Parse XML
        root = ET.fromstring(response.content)
        
        # Namespaces dla sitemap
        namespaces = {
            'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9'
        }
        
        # Znajdź wszystkie URLs
        urls = []
        
        # Sprawdź czy to sitemap index czy zwykły sitemap
        sitemaps = root.findall('.//sm:sitemap/sm:loc', namespaces)
        if sitemaps:
            print("📋 Znaleziono sitemap index, pobieram pod-sitemaps...")
            for sitemap_loc in sitemaps:
                sub_urls = extract_urls_from_sitemap(sitemap_loc.text, None)
                urls.extend(sub_urls)
        else:
            # Zwykły sitemap
            for url in root.findall('.//sm:url/sm:loc', namespaces):
                urls.append(url.text)
        
        print(f"✅ Znaleziono {len(urls)} URLs")
        
        if output_file:
            # Zapisz do pliku
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write("# URLs extracted from sitemap\n")
                f.write(f"# Source: {sitemap_url}\n")
                f.write(f"# Total: {len(urls)}\n\n")
                for url in urls:
                    f.write(f"{url}\n")
            
            print(f"💾 Zapisano do: {output_file}")
        
        return urls
        
    except Exception as e:
        print(f"❌ Błąd: {e}")
        return []


def main():
    parser = argparse.ArgumentParser(
        description='Ekstraktuje URLs z sitemap.xml'
    )
    parser.add_argument(
        'sitemap_url',
        help='URL do sitemap.xml (np. https://customercentric.pl/sitemap.xml)'
    )
    parser.add_argument(
        '-o', '--output',
        default='urls.txt',
        help='Plik wyjściowy (domyślnie: urls.txt)'
    )
    
    args = parser.parse_args()
    
    extract_urls_from_sitemap(args.sitemap_url, args.output)


if __name__ == '__main__':
    main()
