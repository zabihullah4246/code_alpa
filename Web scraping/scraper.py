import requests
from bs4 import BeautifulSoup
import pandas as pd

# --- Configuration ---
# The target website URL
URL = 'http://books.toscrape.com/'
# The name of the output file
output_file = 'scraped_books_data.csv'

def scrape_books(url):
    """
    Fetches book titles and prices from the specified URL using requests and BeautifulSoup.
    """
    print(f"Starting web scrape on: {url}")
    
    # 1. Send an HTTP Request
    try:
        response = requests.get(url)
        # Check for HTTP errors (like 404 or 500)
        response.raise_for_status() 
    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL {url}: {e}")
        return []

    # 2. Parse the HTML
    # 'html.parser' is Python's built-in parser
    soup = BeautifulSoup(response.text, 'html.parser')
    book_data = []

    # 3. Locate and Extract Data
    # Find all HTML elements (containers) that hold one book's information
    # The container on this site is an <article> tag with class 'product_pod'
    book_containers = soup.find_all('article', class_='product_pod')

    for book in book_containers:
        try:
            # Extract Title: find the <a> tag inside the <h3> tag, and get the 'title' attribute
            title_element = book.find('h3').find('a')
            title = title_element['title']

            # Extract Price: find the <p> tag with class 'price_color'
            price_element = book.find('p', class_='price_color')
            price_text = price_element.text.strip()
            
            # Clean the price string (removes the '£' symbol)
            price = price_text.replace('£', '')

            # Store the data as a dictionary
            book_data.append({
                'Title': title,
                'Price': price
            })

        except AttributeError:
            # Skip this container if a required element (like title or price) is missing
            continue 
            
    return book_data

# --- Execution ---
extracted_data = scrape_books(URL)

# 4. Process and Store Data
if extracted_data:
    # Convert the list of dictionaries into a Pandas DataFrame (a structured table)
    df = pd.DataFrame(extracted_data)
    
    # Print a quick preview of the extracted data (NO 'to_markdown' to avoid the error)
    print("\n--- Extracted Data Sample (First 5 Rows) ---")
    print(df.head()) 

    # Save the structured table to a CSV file
    # index=False prevents writing the DataFrame row numbers to the CSV
    df.to_csv(output_file, index=False, encoding='utf-8')
    print(f"\n✅ Successfully scraped {len(df)} books.")
    print(f"Data saved to {output_file}")
else:
    print("❌ No data was extracted.")