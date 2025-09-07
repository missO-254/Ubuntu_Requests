import requests
import os
from urllib.parse import urlparse

def main():
    print(" Welcome to the Ubuntu Image Fetcher")
    print("A mindful tool for collecting images — connection strengthened, community enriched.\n")

    # Ask for one or more URLs
    urls = input("Please enter one or more image URLs (comma-separated): ").split(",")

    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)

    for url in urls:
        url = url.strip()  # remove spaces
        if not url:
            continue

        try:
            # Add browser-like headers to avoid 403 errors
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()

            # Check if response is an image
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"✗ Skipped (not an image): {url}")
                continue

            # Extract filename from URL
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename:
                filename = "downloaded_image.jpg"

            filepath = os.path.join("Fetched_Images", filename)

            # Skip duplicates
            if os.path.exists(filepath):
                print(f" Skipped duplicate: {filename}")
                continue

            # Save the image
            with open(filepath, "wb") as f:
                f.write(response.content)

            print(f"✓ Successfully fetched: {filename}")
            print(f"   → Saved at: {filepath}")

        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error for {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred for {url}: {e}")

    print("\n Done! Remember:")
    print('"A person is a person through other persons." - Ubuntu philosophy')

if __name__ == "__main__":
    main()
