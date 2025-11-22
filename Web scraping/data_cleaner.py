import pandas as pd

# --- File Configuration ---
INPUT_FILE = 'scraped_books_data.csv'
OUTPUT_FILE = 'cleaned_books_data.csv'

def clean_and_analyze_data(input_path, output_path):
    """Loads the scraped data, cleans the Price and Title columns, and performs basic analysis."""
    
    # 1. Load the data from the CSV file
    try:
        df = pd.read_csv(input_path)
        print(f"Data successfully loaded from {input_path}.")
    except FileNotFoundError:
        print(f"Error: {input_path} not found. Please ensure the CSV file is in this folder.")
        return

    # --- Fixing the Price Column ---
    print("\n--- Fixing the Price Column ---")
    
    # Problem: Price looks like 'Â51.77' and is currently a text (string) data type.
    # Fix 1: Remove the unwanted character 'Â'
    df['Price'] = df['Price'].str.replace('Â', '', regex=False)
    
    # Fix 2: Convert the cleaned string column into a decimal number (float)
    df['Price'] = df['Price'].astype(float)
    
    print(f"Price column cleaned and converted to type: {df['Price'].dtype}")

    # --- Fixing the Title Column ---
    print("\n--- Fixing the Title Column ---")
    
    # Problem: Some titles have extra double quotes (e.g., "The Coming Woman...")
    # Fix: Use .str.strip('"') to remove leading/trailing double quotes from the text
    df['Title'] = df['Title'].str.strip('"')
    
    print("Title column cleaned (removed extra quotes).")

    # --- Data Analysis (Optional, but useful!) ---
    average_price = df['Price'].mean()
    print("\n--- Basic Analysis ---")
    print(f"Average Book Price after cleaning: £{average_price:.2f}")

    # --- Save the Cleaned Data ---
    # Save the resulting DataFrame to a new CSV file
    df.to_csv(output_path, index=False, encoding='utf-8')
    print(f"\n✅ Successfully cleaned data and saved to {output_path}")
    
# Execute the function
clean_and_analyze_data(INPUT_FILE, OUTPUT_FILE)