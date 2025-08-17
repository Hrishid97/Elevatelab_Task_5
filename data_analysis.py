#!/usr/bin/env python3
"""
Sales Data Analysis using Pandas
Simple script demonstrating CSV loading, groupby operations, and plotting
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load CSV file
print("Loading sales data...")
df = pd.read_csv('sales_data.csv')

# Basic info
print("\nDataset Info:")
print(f"Shape: {df.shape}")
print(f"Columns: {list(df.columns)}")

# Convert Date to datetime
df['Date'] = pd.to_datetime(df['Date'])

# 1. Group by Category and sum revenue
print("\n1. Revenue by Category:")
category_revenue = df.groupby('Category')['Total_Amount'].sum().sort_values(ascending=False)
print(category_revenue)

# 2. Group by Region and sum revenue
print("\n2. Revenue by Region:")
region_revenue = df.groupby('Region')['Total_Amount'].sum().sort_values(ascending=False)
print(region_revenue)

# 3. Group by Product and sum quantities
print("\n3. Total Quantity by Product:")
product_qty = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False)
print(product_qty.head())

# Create visualizations
plt.style.use('default')
fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Plot 1: Revenue by Category
category_revenue.plot(kind='bar', ax=axes[0,0], color='skyblue')
axes[0,0].set_title('Revenue by Category')
axes[0,0].set_ylabel('Revenue ($)')

# Plot 2: Revenue by Region
region_revenue.plot(kind='pie', ax=axes[0,1], autopct='%1.1f%%')
axes[0,1].set_title('Revenue Distribution by Region')

# Plot 3: Top 5 Products by Revenue
top_products = df.groupby('Product')['Total_Amount'].sum().sort_values(ascending=False).head(5)
top_products.plot(kind='barh', ax=axes[1,0], color='lightgreen')
axes[1,0].set_title('Top 5 Products by Revenue')
axes[1,0].set_xlabel('Revenue ($)')

# Plot 4: Sales by Sales Rep
sales_rep = df.groupby('Sales_Rep')['Total_Amount'].sum().sort_values(ascending=False)
sales_rep.plot(kind='bar', ax=axes[1,1], color='salmon')
axes[1,1].set_title('Revenue by Sales Rep')
axes[1,1].set_ylabel('Revenue ($)')
axes[1,1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('sales_analysis_charts.png', dpi=300, bbox_inches='tight')
plt.show()

# Export results
category_revenue.to_csv('category_revenue.csv')
region_revenue.to_csv('region_revenue.csv')
print("\nResults exported to CSV files!")
print("Charts saved as 'sales_analysis_charts.png'")

# Summary statistics
print("\n=== SUMMARY ===")
print(f"Total Revenue: ${df['Total_Amount'].sum():,.2f}")
print(f"Total Orders: {len(df)}")
print(f"Average Order Value: ${df['Total_Amount'].mean():.2f}")
print(f"Top Category: {category_revenue.index[0]} (${category_revenue.iloc[0]:,.2f})")
print(f"Top Region: {region_revenue.index[0]} (${region_revenue.iloc[0]:,.2f})")
