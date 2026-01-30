import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set style for premium aesthetics
plt.style.use('ggplot')
sns.set_palette("husl")
sns.set_context("talk")  # larger fonts for readability

def load_data(file_path):
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        return None
    return pd.read_csv(file_path)

def visualize_sales(data):
    # Ensure Date is datetime
    data['Date'] = pd.to_datetime(data['Date'])
    
    # Create a directory to save plots
    if not os.path.exists('sales_visualizations'):
        os.makedirs('sales_visualizations')
    
    # 1. Price Distribution (Histogram)
    plt.figure(figsize=(12, 6))
    sns.histplot(data['UnitPrice'], bins=30, kde=True, color='purple')
    plt.title('Distribution of Unit Prices')
    plt.xlabel('Unit Price ($)')
    plt.ylabel('Frequency')
    plt.tight_layout()
    plt.savefig('sales_visualizations/price_distribution.png')
    print("Saved price_distribution.png")
    # plt.show()
    
    # 2. Sales by Material (Bar Chart)
    plt.figure(figsize=(12, 6))
    # Aggregate sales by material
    material_sales = data.groupby('Material')['TotalAmount'].sum().sort_values(ascending=False).reset_index()
    
    sns.barplot(x='Material', y='TotalAmount', data=material_sales, palette='viridis')
    plt.title('Total Sales Revenue by Material')
    plt.xlabel('Material')
    plt.ylabel('Total Sales ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('sales_visualizations/sales_by_material.png')
    print("Saved sales_by_material.png")
    # plt.show()

    # 3. Average Price by Material (Box Plot)
    plt.figure(figsize=(12, 6))
    sns.boxplot(x='Material', y='UnitPrice', data=data, palette='coolwarm')
    plt.title('Unit Price Distribution by Material')
    plt.xlabel('Material')
    plt.ylabel('Unit Price ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('sales_visualizations/price_by_material_boxplot.png')
    print("Saved price_by_material_boxplot.png")
    # plt.show()
    
    # 4. Sales Trends over Time (Line Chart) - Extra perspective
    # Group by Month
    data['Month'] = data['Date'].dt.to_period('M')
    monthly_sales = data.groupby('Month')['TotalAmount'].sum()
    monthly_sales.index = monthly_sales.index.astype(str)
    
    plt.figure(figsize=(14, 7))
    plt.plot(monthly_sales.index, monthly_sales.values, marker='o', linestyle='-', color='teal', linewidth=2)
    plt.title('Monthly Sales Trend')
    plt.xlabel('Month')
    plt.ylabel('Total Sales ($)')
    plt.xticks(rotation=45)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.savefig('sales_visualizations/monthly_sales_trend.png')
    print("Saved monthly_sales_trend.png")
    # plt.show()
    
    # 5. Price vs Quantity (Scatter Plot)
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='UnitPrice', y='Quantity', data=data, alpha=0.5, hue='Category')
    plt.title('Price vs Quantity Sold')
    plt.xlabel('Unit Price ($)')
    plt.ylabel('Quantity')
    plt.tight_layout()
    plt.savefig('sales_visualizations/price_vs_quantity.png')
    print("Saved price_vs_quantity.png")
    
    print("\nAll visualizations saved to 'sales_visualizations' folder.")

if __name__ == "__main__":
    data_file = 'historical_sales_data.csv'
    df = load_data(data_file)
    if df is not None:
        visualize_sales(df)
