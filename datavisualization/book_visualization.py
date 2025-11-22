import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- Configuration & Data Loading ---
INPUT_FILE = 'scraped_all_books_data.csv'
RATING_MAP = {
    'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5
}

# Load the data and perform the necessary cleaning/transformation (from EDA)
try:
    df = pd.read_csv(INPUT_FILE)
    # Convert the Rating_Text column into a numerical score (1-5)
    df['Rating_Score'] = df['Rating_Text'].map(RATING_MAP)
    print(f"Data loaded and cleaned for visualization. Total books: {df.shape[0]}")
except FileNotFoundError:
    print(f"Error: {INPUT_FILE} not found. Cannot proceed with visualization.")
    exit()

# ----------------------------------------------------------------------
# STEP 1: Visualize Price Distribution (Histogram)
# ----------------------------------------------------------------------
def plot_price_distribution(data):
    """Creates a histogram to visualize the distribution of book prices."""
    # Set the size of the plot
    plt.figure(figsize=(10, 6))
    
    # Use seaborn's histplot: x='Price', 20 bins, and KDE (Kernel Density Estimate) line
    sns.histplot(data=data, x='Price', bins=20, kde=True, color='#00796B')
    
    # Add titles and labels
    plt.title('Visualization 1: Distribution of Book Prices', fontsize=16)
    plt.xlabel('Price (£)', fontsize=12)
    plt.ylabel('Number of Books', fontsize=12)
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Display the plot
    plt.show()

# ----------------------------------------------------------------------
# STEP 2: Visualize Price vs. Rating (Bar Chart)
# ----------------------------------------------------------------------
# ----------------------------------------------------------------------
# STEP 2: Visualize Price vs. Rating (Bar Chart) - CORRECTED
# ----------------------------------------------------------------------
def plot_price_by_rating(data):
    """Creates a bar chart to compare the average price across different ratings."""
    
    # 1. Aggregate data: Group by rating and calculate the mean price
    rating_avg_price = data.groupby('Rating_Score')['Price'].mean().reset_index()
    
    # 2. RENAME THE COLUMN to match what the rest of the function expects
    rating_avg_price.rename(columns={'Price': 'Average_Price'}, inplace=True) 
    
    plt.figure(figsize=(8, 6))
    
    # Create the bar plot (Now 'Average_Price' exists!)
    sns.barplot(
        data=rating_avg_price, 
        x='Rating_Score', 
        y='Average_Price', 
        palette='viridis'
    )
    
    plt.title('Visualization 2: Average Book Price by Star Rating', fontsize=16)
    plt.xlabel('Star Rating (1 = Low, 5 = High)', fontsize=12)
    plt.ylabel('Average Price (£)', fontsize=12)
    plt.ylim(30, 40)
    
    # Add data labels on the bars
    for index, row in rating_avg_price.iterrows():
        # Note: We use the column names 'Rating_Score' and 'Average_Price' here
        plt.text(row.Rating_Score, row.Average_Price + 0.5, f'£{row.Average_Price:.2f}', 
                 color='black', ha="center")
    
    plt.show()

# ----------------------------------------------------------------------
# Execution
# ----------------------------------------------------------------------
# Run the visualization functions
plot_price_distribution(df)
plot_price_by_rating(df)

print("\n Data Visualization Task Performed. Two plots should have appeared.")