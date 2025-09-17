import requests
import os
from urllib.parse import urlparse
from datetime import datetime

# Configuration
SAVE_DIR = "Fetched_Images"
MAX_SIZE = 5 * 1024 * 1024  # 5MB

def is_valid_image(response):
    content_type = response.headers.get('Content-Type', '')
    if not content_type.startswith('image/'):
        print(f"✗ Skipping non-image content: {content_type}")
        return False

    content_length = response.headers.get('Content-Length')
    if content_length and int(content_length) > MAX_SIZE:
        print(f"✗ Skipping large file ({int(content_length)} bytes)")
        return False

    return True

def fetch_image(url):
    if not url.startswith("https://"):
        print(f"✗ Skipping insecure URL: {url}")
        return

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        if not is_valid_image(response):
            return

        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path) or "downloaded_image.jpg"
        filepath = os.path.join(SAVE_DIR, filename)

        if os.path.exists(filepath):
            print(f"✓ Skipped (already exists): {filename}")
            return

        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print(f"🕊️ Fetched at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("🌍 Thank you to the creators who share freely.\n")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    os.makedirs(SAVE_DIR, exist_ok=True)

    urls = input("Enter image URLs separated by commas:\n").split(',')

    for url in urls:
        fetch_image(url.strip())

    print("Connection strengthened. Community enriched.")
    print('"A person is a person through other persons." – Ubuntu philosophy')

if __name__ == "__main__":
    main()