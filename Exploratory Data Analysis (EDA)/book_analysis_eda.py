import pandas as pd

# Define the input file path
INPUT_FILE = 'scraped_all_books_data.csv'

# Dictionary to map text ratings to numerical values for transformation
RATING_MAP = {
    'One': 1,
    'Two': 2,
    'Three': 3,
    'Four': 4,
    'Five': 5
}

def perform_eda(input_path):
    """Performs Exploratory Data Analysis (EDA) on the scraped book dataset."""
    
    print("--- Starting Exploratory Data Analysis (EDA) ---")
    
    # 1. Load the Data
    try:
        df = pd.read_csv(input_path)
        print(f"Data successfully loaded. Total rows (books): {df.shape[0]}")
    except FileNotFoundError:
        print(f"Error: {input_path} not found. Please ensure the CSV is in this folder.")
        return

    # ----------------------------------------------------------------------
    # 🔎 Step 2: Explore Data Structure and Types
    # ----------------------------------------------------------------------
    print("\n## 1. Data Structure and Types (df.info())")
    
    # Check column names, non-null counts, and data types
    df.info()

    print("\n## 2. Descriptive Statistics (df.describe())")
    
    # Get statistical summary for the numerical 'Price' column
    print(df.describe().T) # Transpose (.T) makes the output easier to read
    
    # What to understand: The output confirms Price is numeric. The min/max values 
    # and mean give us the general price range and center.
    
    # ----------------------------------------------------------------------
    # 🧹 Step 3: Data Cleaning/Feature Engineering
    # ----------------------------------------------------------------------
    print("\n## 3. Data Transformation: Converting Rating Text to Number")
    
    # Convert the 'Rating_Text' column into a numerical score (1-5)
    df['Rating_Score'] = df['Rating_Text'].map(RATING_MAP)
    
    print(f"New column 'Rating_Score' created. Sample (first 5 rows):")
    print(df[['Rating_Text', 'Rating_Score']].head())

    # ----------------------------------------------------------------------
    # 📈 Step 4: Identify Trends, Patterns, and Anomalies
    # ----------------------------------------------------------------------
    
    # 4a. Analyze Trends: Price vs. Rating
    print("\n## 4a: Trend Analysis - Average Price by Rating")
    
    # Group by the numerical rating and calculate the mean and standard deviation of the Price
    rating_trends = df.groupby('Rating_Score')['Price'].agg(['mean', 'std', 'count']).reset_index()
    rating_trends.columns = ['Rating', 'Average_Price', 'Price_Std_Dev', 'Book_Count']
    
    # Format for clean output
    print(rating_trends.round(2).to_markdown(index=False))

    # What to understand: This table directly tests our hypothesis: does higher rating mean higher price?
    # It also shows which ratings are most common (Book_Count).

    # 4b. Analyze Patterns: Distribution of Ratings (Popularity)
    print("\n## 4b: Pattern Analysis - Distribution of Books by Rating")
    
    # Count the number of books for each rating and display as a percentage
    rating_counts = df['Rating_Score'].value_counts(normalize=True).mul(100).sort_index()
    print("Percentage of books per rating:")
    print(rating_counts.map('{:.2f}%'.format).to_markdown(headers=['Rating Score', 'Percentage']))

    # 4c. Detect Potential Data Issues (Anomalies)
    print("\n## 4c: Anomaly/Quality Check")
    
    # Check for missing values (should be 0 since the scraping was clean)
    print("Missing Values Check (df.isnull().sum()):")
    print(df.isnull().sum().to_markdown()) 

    # Check for duplicate titles (since titles on the site are generally unique)
    num_duplicate_titles = df['Title'].duplicated().sum()
    print(f"\nNumber of duplicate book titles found: {num_duplicate_titles}")
    
    # Anomaly Check: Outliers (e.g., extremely high prices)
    # The max price from describe() is 59.99, which is fine, but we can check the most expensive books:
    top_5_expensive = df.nlargest(5, 'Price')[['Title', 'Price']]
    print("\nTop 5 Most Expensive Books (Check for extreme outliers):")
    print(top_5_expensive.to_markdown(index=False))
    
    print("\n--- EDA Task Complete ---")

# Execute the EDA function
perform_eda(INPUT_FILE)