import requests
from bs4 import BeautifulSoup
import pandas as pd

# --- Configuration ---
# Base URL for the entire site's catalogue folder
BASE_URL = 'http://books.toscrape.com/catalogue/'
# Starting page is index.html
START_URL = 'http://books.toscrape.com/index.html'
output_file = 'scraped_all_books_data.csv'

def scrape_page(url):
    """Fetches and parses a single page, returning extracted book data."""
    try:
        response = requests.get(url)
        response.raise_for_status() 
    except requests.exceptions.RequestException as e:
        # Stop and report the error if the page can't be fetched
        print(f"Error fetching URL {url}: {e}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')
    page_data = []

    # Find all book containers
    book_containers = soup.find_all('article', class_='product_pod')

    for book in book_containers:
        try:
            # Extract Title
            title_element = book.find('h3').find('a')
            title = title_element['title']

            # Extract Price
            price_element = book.find('p', class_='price_color')
            price_text = price_element.text.strip()
            
            # Extract Rating
            rating_element = book.find('p', class_='star-rating')
            rating_class = rating_element['class'][1] 
            
            # Store data
            page_data.append({
                'Title': title,
                'Price_Raw': price_text,
                'Rating_Text': rating_class 
            })

        except (AttributeError, KeyError):
            continue 
            
    return page_data

def scrape_all_pages():
    """Loops through all pages on the website to collect the full dataset."""
    all_books_data = []
    current_page_number = 1
    current_url = START_URL
    
    print("--- Starting Full Web Scraping ---")
    
    while True:
        print(f"Scraping Page {current_page_number}: {current_url}")
        
        # 1. Scrape the current page
        page_data = scrape_page(current_url)
        all_books_data.extend(page_data)
        
        # Check if scraping failed for the current page
        if not page_data and current_page_number > 1:
            print("Failed to get data for this page. Stopping.")
            break
        
        # 2. Find the 'Next' page link for navigation
        try:
            # Get the HTML content to find the next button (re-requesting to ensure we have the correct soup object for navigation)
            response = requests.get(current_url)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            next_link_tag = soup.find('li', class_='next')
            
            if next_link_tag and next_link_tag.find('a'):
                next_page_relative_path = next_link_tag.find('a')['href']
                
                # --- FIX APPLIED HERE ---
                if current_page_number == 1:
                    # Page 1's link is relative to the domain root
                    current_url = 'http://books.toscrape.com/' + next_page_relative_path
                else:
                    # All subsequent links are relative to the /catalogue/ folder
                    current_url = BASE_URL + next_page_relative_path
                # --- END FIX ---
                
                current_page_number += 1
            else:
                # No 'next' link found, we're on the last page.
                print("Finished: No more pages found.")
                break
                
        except requests.exceptions.RequestException as e:
            print(f"Error checking for next page: {e}. Stopping.")
            break
            
    return all_books_data

# --- Execution ---
full_extracted_data = scrape_all_pages()

# 3. Process, Clean, and Store Data
if full_extracted_data:
    df = pd.DataFrame(full_extracted_data)
    
    # --- Data Cleaning (Integrated) ---
    # Fix Price (remove currency symbols and convert to float)
    df['Price'] = df['Price_Raw'].str.replace('Â', '').str.replace('£', '').astype(float)
    
    # Clean Title (remove extra quotes)
    df['Title'] = df['Title'].str.strip('"')
    
    # Drop the raw column 
    df = df.drop(columns=['Price_Raw'])

    print("\n--- Extracted and Cleaned Data Summary ---")
    print(df.head())
    print(f"\n✅ Successfully scraped and cleaned a total of {len(df)} books.")

    # Save to CSV
    df.to_csv(output_file, index=False, encoding='utf-8')
    print(f"Data saved to {output_file}")
else:
    print("❌ No data was extracted.")