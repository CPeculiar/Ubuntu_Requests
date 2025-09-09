import requests
import os
import hashlib
from urllib.parse import urlparse

def main():
    print("Welcome to the Enhanced Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Get URLs from user (multiple URLs separated by commas)
    urls_input = input("Please enter image URL(s) (separate multiple URLs with commas): ")
    urls = [url.strip() for url in urls_input.split(',')]
    
    os.makedirs("Fetched_Images", exist_ok=True)
    downloaded_hashes = set()
    
    for url in urls:
        try:
            # Check headers first
            head_response = requests.head(url, timeout=10)
            content_type = head_response.headers.get('content-type', '')
            
            if not content_type.startswith('image/'):
                print(f"✗ {url}: Not an image file (Content-Type: {content_type})")
                continue
                
            # Fetch the image
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            # Check for duplicates using content hash
            content_hash = hashlib.md5(response.content).hexdigest()
            if content_hash in downloaded_hashes:
                print(f"✗ Duplicate image detected, skipping: {url}")
                continue
                
            downloaded_hashes.add(content_hash)
            
            # Extract filename
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            
            if not filename or '.' not in filename:
                ext = content_type.split('/')[-1] if '/' in content_type else 'jpg'
                filename = f"image_{content_hash[:8]}.{ext}"
                
            filepath = os.path.join("Fetched_Images", filename)
            
            with open(filepath, 'wb') as f:
                f.write(response.content)
                
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred with {url}: {e}")
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()