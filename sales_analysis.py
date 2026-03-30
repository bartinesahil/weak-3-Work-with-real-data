import pandas as pd

# Load dataset
df = pd.read_csv('sales_data.csv')

# Display first rows
print("First 5 Rows:\n", df.head())

# Basic info
print("\nShape:", df.shape)
print("\nColumns:", df.columns)
print("\nInfo:")
print(df.info())

# Check missing values
print("\nMissing Values:\n", df.isnull().sum())

# Fill missing values
df = df.fillna(0)

# Remove duplicates
df = df.drop_duplicates()

# Total Revenue
total_revenue = df['Total_Sales'].sum()

# Best selling product
best_product = df.groupby('Product')['Total_Sales'].sum().idxmax()

# Average sales
average_sales = df['Total_Sales'].mean()

# Max & Min sales
max_sales = df['Total_Sales'].max()
min_sales = df['Total_Sales'].min()

# Print results
print("\n📊 Sales Analysis Report")
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print(f"Best Selling Product: {best_product}")
print(f"Average Sales: ₹{average_sales:.2f}")
print(f"Highest Sale: ₹{max_sales:.2f}")
print(f"Lowest Sale: ₹{min_sales:.2f}")