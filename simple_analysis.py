"""
SIMPLE SALES ANALYSIS - Beginner Version
=========================================
This is a simplified version focused on the core concepts:
1. Connect to SQLite database
2. Run basic SQL queries
3. Display results
4. Create simple charts
"""

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

print("=" * 50)
print("SIMPLE SALES ANALYSIS")
print("=" * 50)

# ==========================================
# STEP 1: Connect to Database
# ==========================================
print("\n📁 Step 1: Connecting to database...")
conn = sqlite3.connect('sales_data.db')
print("✓ Connected to sales_data.db")

# ==========================================
# STEP 2: Basic Query - Sales by Product
# ==========================================
print("\n📊 Step 2: Getting sales by product...")

query = """
    SELECT 
        product,
        SUM(quantity) AS total_qty,
        SUM(quantity * price) AS revenue
    FROM sales
    GROUP BY product
"""

# Load data into pandas
df = pd.read_sql_query(query, conn)

# Display results
print("\nSales Summary by Product:")
print(df)

# ==========================================
# STEP 3: Create Simple Bar Chart
# ==========================================
print("\n📈 Step 3: Creating chart...")

# Create bar chart
plt.figure(figsize=(10, 6))
plt.bar(df['product'], df['revenue'], color='steelblue')
plt.xlabel('Product')
plt.ylabel('Revenue ($)')
plt.title('Revenue by Product')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()

# Save chart
plt.savefig('simple_sales_chart.png', dpi=150)
print("✓ Chart saved as: simple_sales_chart.png")

# Display chart
plt.show()

# ==========================================
# STEP 4: Another Query - Total Revenue
# ==========================================
print("\n💰 Step 4: Getting total revenue...")

query2 = """
    SELECT 
        SUM(quantity * price) AS total_revenue,
        COUNT(*) AS total_sales,
        AVG(quantity * price) AS avg_sale
    FROM sales
"""

df2 = pd.read_sql_query(query2, conn)

print("\nOverall Summary:")
print(f"Total Revenue: ${df2['total_revenue'].values[0]:,.2f}")
print(f"Total Sales: {df2['total_sales'].values[0]}")
print(f"Average Sale: ${df2['avg_sale'].values[0]:,.2f}")

# ==========================================
# STEP 5: Close Connection
# ==========================================
conn.close()
print("\n✓ Database connection closed")
print("\n" + "=" * 50)
print("ANALYSIS COMPLETE!")
print("=" * 50)
