
import requests
from bs4 import BeautifulSoup
import certifi
import sys
from urllib.parse import urljoin, urlparse

def scan_website(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/115.0.0.0 Safari/537.36"
        }

        response = requests.get(url, headers=headers, verify=certifi.where())
        print(f"Status code: {response.status_code}")

        soup = BeautifulSoup(response.text, 'html.parser')

        # --- Forms ---
        forms = soup.find_all('form')
        print(f"\nFound {len(forms)} form(s) on the page.")
        for i, form in enumerate(forms, 1):
            action = form.get('action')
            method = form.get('method', 'GET').upper()
            full_action = urljoin(url, action) if action else '(no action)'
            is_insecure = full_action.startswith('http://')
            print(f"\nForm #{i}:")
            print(f"  Action: {full_action}")
            print(f"  Method: {method}")
            if is_insecure:
                print("  [!] Warning: Form action is not secure (HTTP)")
            inputs = form.find_all('input')
            for inp in inputs:
                name = inp.get('name')
                typ = inp.get('type', 'text')
                print(f"    Input: name='{name}', type='{typ}'")

        # --- Links ---
        links = soup.find_all('a', href=True)
        print(f"\nFound {len(links)} link(s) on the page.")
        for i, link in enumerate(links, 1):
            href = urljoin(url, link['href'])
            print(f"  Link #{i}: {href}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        target_url = sys.argv[1]
    else:
        target_url = input("Enter the website URL to scan: ")
    scan_website(target_url)
