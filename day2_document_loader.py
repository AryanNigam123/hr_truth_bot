# day2_document_loader.py - Loading HR policies from the web
import requests
from bs4 import BeautifulSoup

print("🌐 Day 2: Loading HR Policies from the Web")
print("=" * 55)

# URL for Stanford's Staff Employment Policies
url = "https://adminguide.stanford.edu/chapters/human-resources/staff-employment-policies"

try:
    print(f"📡 Fetching content from: {url}")
    response = requests.get(url)
    response.raise_for_status()  # Check if the request was successful

    # Parse the HTML content
    soup = BeautifulSoup(response.text, 'html.parser')

    # Find the main content area (adjust selector if needed)
    main_content = soup.find('main')
    if main_content:
        # Get all text and clean it up a bit
        page_text = main_content.get_text(separator=' ', strip=True)

        print("✅ Page content fetched successfully!")
        print(f"\n--- Content Preview (first 1000 chars) ---")
        print(page_text[:1000] + "...")
        print(f"\n📊 Total characters fetched: {len(page_text):,}")

        # Save the text to a file for future use (like chunking tomorrow)
        with open("hr_policies.txt", "w", encoding="utf-8") as f:
            f.write(page_text)
        print("\n💾 Full text saved to 'hr_policies.txt' in your project folder.")

    else:
        print("❌ Could not find the main content on the page.")

except requests.exceptions.RequestException as e:
    print(f"❌ Failed to fetch the webpage: {e}")
    print("   Please check your internet connection or the URL.")

print("=" * 55)
print("✅ Day 2 Complete. You've scraped real HR policy text!")
print("Next: We will 'chunk' this text for the AI to process.")