"""
Sales Data Analysis with SQLite and Python
==========================================
This script demonstrates:
1. Creating an SQLite database
2. Inserting sample sales data
3. Running SQL queries for analysis
4. Visualizing results with matplotlib
"""

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import datetime, timedelta
import random

# ==========================================
# STEP 1: CREATE DATABASE AND TABLE
# ==========================================

def create_database():
    """Create SQLite database and sales table"""
    print("=" * 50)
    print("STEP 1: Creating Database")
    print("=" * 50)
    
    # Connect to database (creates if doesn't exist)
    conn = sqlite3.connect('sales_data.db')
    cursor = conn.cursor()
    
    # Drop table if exists (for fresh start)
    cursor.execute('DROP TABLE IF EXISTS sales')
    
    # Create sales table
    cursor.execute('''
        CREATE TABLE sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product TEXT NOT NULL,
            category TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            sale_date DATE NOT NULL,
            region TEXT NOT NULL,
            sales_person TEXT NOT NULL
        )
    ''')
    
    print("✓ Database 'sales_data.db' created successfully")
    print("✓ Table 'sales' created with columns:")
    print("  - id, product, category, quantity, price, sale_date, region, sales_person")
    
    conn.commit()
    return conn

# ==========================================
# STEP 2: INSERT SAMPLE DATA
# ==========================================

def insert_sample_data(conn):
    """Insert realistic sample sales data"""
    print("\n" + "=" * 50)
    print("STEP 2: Inserting Sample Data")
    print("=" * 50)
    
    cursor = conn.cursor()
    
    # Sample products with categories and prices
    products = [
        ('Laptop', 'Electronics', 899.99),
        ('Mouse', 'Electronics', 29.99),
        ('Keyboard', 'Electronics', 79.99),
        ('Monitor', 'Electronics', 299.99),
        ('Desk Chair', 'Furniture', 199.99),
        ('Standing Desk', 'Furniture', 449.99),
        ('Desk Lamp', 'Furniture', 39.99),
        ('Notebook', 'Office Supplies', 4.99),
        ('Pen Set', 'Office Supplies', 12.99),
        ('Printer Paper', 'Office Supplies', 24.99),
    ]
    
    regions = ['North', 'South', 'East', 'West', 'Central']
    sales_people = ['Alice Johnson', 'Bob Smith', 'Carol Davis', 'David Lee', 'Emma Wilson']
    
    # Generate 50 sales records
    sales_data = []
    start_date = datetime.now() - timedelta(days=90)
    
    for i in range(50):
        product, category, price = random.choice(products)
        quantity = random.randint(1, 10)
        sale_date = start_date + timedelta(days=random.randint(0, 90))
        region = random.choice(regions)
        sales_person = random.choice(sales_people)
        
        sales_data.append((
            product,
            category,
            quantity,
            price,
            sale_date.strftime('%Y-%m-%d'),
            region,
            sales_person
        ))
    
    # Insert data
    cursor.executemany('''
        INSERT INTO sales (product, category, quantity, price, sale_date, region, sales_person)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', sales_data)
    
    conn.commit()
    
    print(f"✓ Inserted {len(sales_data)} sales records")
    print(f"✓ Date range: Last 90 days")
    print(f"✓ Products: {len(products)} different products")
    print(f"✓ Regions: {len(regions)} regions")
    print(f"✓ Sales people: {len(sales_people)} team members")

# ==========================================
# STEP 3: RUN SQL QUERIES
# ==========================================

def run_basic_queries(conn):
    """Run basic SQL queries and display results"""
    print("\n" + "=" * 50)
    print("STEP 3: Running SQL Queries")
    print("=" * 50)
    
    # Query 1: Total sales by product
    print("\n📊 QUERY 1: Total Sales by Product")
    print("-" * 50)
    
    query1 = """
        SELECT 
            product,
            SUM(quantity) AS total_quantity,
            SUM(quantity * price) AS total_revenue,
            COUNT(*) AS num_transactions,
            AVG(quantity) AS avg_quantity_per_sale
        FROM sales
        GROUP BY product
        ORDER BY total_revenue DESC
    """
    
    df1 = pd.read_sql_query(query1, conn)
    print(df1.to_string(index=False))
    
    # Query 2: Total sales by category
    print("\n📊 QUERY 2: Total Sales by Category")
    print("-" * 50)
    
    query2 = """
        SELECT 
            category,
            SUM(quantity) AS total_quantity,
            SUM(quantity * price) AS total_revenue,
            COUNT(*) AS num_transactions
        FROM sales
        GROUP BY category
        ORDER BY total_revenue DESC
    """
    
    df2 = pd.read_sql_query(query2, conn)
    print(df2.to_string(index=False))
    
    # Query 3: Sales by region
    print("\n📊 QUERY 3: Sales by Region")
    print("-" * 50)
    
    query3 = """
        SELECT 
            region,
            SUM(quantity * price) AS total_revenue,
            COUNT(*) AS num_transactions
        FROM sales
        GROUP BY region
        ORDER BY total_revenue DESC
    """
    
    df3 = pd.read_sql_query(query3, conn)
    print(df3.to_string(index=False))
    
    # Query 4: Top performing sales people
    print("\n📊 QUERY 4: Top Performing Sales People")
    print("-" * 50)
    
    query4 = """
        SELECT 
            sales_person,
            SUM(quantity * price) AS total_revenue,
            COUNT(*) AS num_sales,
            AVG(quantity * price) AS avg_sale_value
        FROM sales
        GROUP BY sales_person
        ORDER BY total_revenue DESC
    """
    
    df4 = pd.read_sql_query(query4, conn)
    print(df4.to_string(index=False))
    
    return df1, df2, df3, df4

# ==========================================
# STEP 4: CREATE SUMMARY STATISTICS
# ==========================================

def display_summary_statistics(conn):
    """Display overall summary statistics"""
    print("\n" + "=" * 50)
    print("STEP 4: Summary Statistics")
    print("=" * 50)
    
    query = """
        SELECT 
            COUNT(*) AS total_transactions,
            SUM(quantity) AS total_items_sold,
            SUM(quantity * price) AS total_revenue,
            AVG(quantity * price) AS average_sale_value,
            MIN(sale_date) AS first_sale,
            MAX(sale_date) AS last_sale
        FROM sales
    """
    
    df = pd.read_sql_query(query, conn)
    
    print(f"\n📈 OVERALL SALES SUMMARY")
    print(f"{'─' * 50}")
    print(f"Total Transactions:    {df['total_transactions'].values[0]:>10}")
    print(f"Total Items Sold:      {df['total_items_sold'].values[0]:>10}")
    print(f"Total Revenue:         ${df['total_revenue'].values[0]:>10,.2f}")
    print(f"Average Sale Value:    ${df['average_sale_value'].values[0]:>10,.2f}")
    print(f"First Sale Date:       {df['first_sale'].values[0]:>10}")
    print(f"Last Sale Date:        {df['last_sale'].values[0]:>10}")

# ==========================================
# STEP 5: CREATE VISUALIZATIONS
# ==========================================

def create_visualizations(df1, df2, df3, df4):
    """Create and save visualization charts"""
    print("\n" + "=" * 50)
    print("STEP 5: Creating Visualizations")
    print("=" * 50)
    
    # Set style for better-looking charts
    plt.style.use('seaborn-v0_8-darkgrid')
    
    # Create figure with 4 subplots
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle('Sales Data Analysis Dashboard', fontsize=20, fontweight='bold', y=0.995)
    
    # Chart 1: Revenue by Product (Top 10)
    df1_top10 = df1.head(10)
    axes[0, 0].barh(df1_top10['product'], df1_top10['total_revenue'], color='steelblue')
    axes[0, 0].set_xlabel('Total Revenue ($)', fontsize=12)
    axes[0, 0].set_title('Top 10 Products by Revenue', fontsize=14, fontweight='bold')
    axes[0, 0].grid(axis='x', alpha=0.3)
    
    # Add value labels
    for i, v in enumerate(df1_top10['total_revenue']):
        axes[0, 0].text(v, i, f' ${v:,.0f}', va='center')
    
    # Chart 2: Revenue by Category
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    axes[0, 1].bar(df2['category'], df2['total_revenue'], color=colors)
    axes[0, 1].set_ylabel('Total Revenue ($)', fontsize=12)
    axes[0, 1].set_title('Revenue by Category', fontsize=14, fontweight='bold')
    axes[0, 1].tick_params(axis='x', rotation=45)
    axes[0, 1].grid(axis='y', alpha=0.3)
    
    # Add value labels
    for i, v in enumerate(df2['total_revenue']):
        axes[0, 1].text(i, v, f'${v:,.0f}', ha='center', va='bottom', fontweight='bold')
    
    # Chart 3: Revenue by Region
    axes[1, 0].pie(df3['total_revenue'], labels=df3['region'], autopct='%1.1f%%',
                   startangle=90, colors=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
    axes[1, 0].set_title('Revenue Distribution by Region', fontsize=14, fontweight='bold')
    
    # Chart 4: Sales Person Performance
    axes[1, 1].bar(df4['sales_person'], df4['total_revenue'], color='coral')
    axes[1, 1].set_ylabel('Total Revenue ($)', fontsize=12)
    axes[1, 1].set_title('Sales Person Performance', fontsize=14, fontweight='bold')
    axes[1, 1].tick_params(axis='x', rotation=45, labelsize=10)
    axes[1, 1].grid(axis='y', alpha=0.3)
    
    # Add value labels
    for i, v in enumerate(df4['total_revenue']):
        axes[1, 1].text(i, v, f'${v:,.0f}', ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.savefig('sales_dashboard.png', dpi=300, bbox_inches='tight')
    print("✓ Created comprehensive dashboard: sales_dashboard.png")
    
    # Create individual detailed charts
    
    # Detailed Product Revenue Chart
    plt.figure(figsize=(12, 8))
    plt.barh(df1['product'], df1['total_revenue'], color='steelblue', edgecolor='navy', linewidth=1.5)
    plt.xlabel('Total Revenue ($)', fontsize=14, fontweight='bold')
    plt.ylabel('Product', fontsize=14, fontweight='bold')
    plt.title('Revenue by Product - Detailed View', fontsize=16, fontweight='bold', pad=20)
    plt.grid(axis='x', alpha=0.3, linestyle='--')
    
    # Add value labels
    for i, v in enumerate(df1['total_revenue']):
        plt.text(v, i, f' ${v:,.2f}', va='center', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('revenue_by_product.png', dpi=300, bbox_inches='tight')
    print("✓ Created product chart: revenue_by_product.png")
    
    # Quantity Sold Chart
    plt.figure(figsize=(12, 8))
    plt.bar(df1['product'], df1['total_quantity'], color='forestgreen', edgecolor='darkgreen', linewidth=1.5)
    plt.xlabel('Product', fontsize=14, fontweight='bold')
    plt.ylabel('Total Quantity Sold', fontsize=14, fontweight='bold')
    plt.title('Quantity Sold by Product', fontsize=16, fontweight='bold', pad=20)
    plt.xticks(rotation=45, ha='right')
    plt.grid(axis='y', alpha=0.3, linestyle='--')
    
    # Add value labels
    for i, v in enumerate(df1['total_quantity']):
        plt.text(i, v, str(v), ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('quantity_by_product.png', dpi=300, bbox_inches='tight')
    print("✓ Created quantity chart: quantity_by_product.png")
    
    print("\n📁 Charts saved:")
    print("  1. sales_dashboard.png - Comprehensive 4-chart dashboard")
    print("  2. revenue_by_product.png - Detailed product revenue")
    print("  3. quantity_by_product.png - Product quantities sold")

# ==========================================
# STEP 6: EXPORT DATA TO CSV
# ==========================================

def export_to_csv(conn):
    """Export query results to CSV files"""
    print("\n" + "=" * 50)
    print("STEP 6: Exporting Data to CSV")
    print("=" * 50)
    
    # Export full sales data
    query = "SELECT * FROM sales ORDER BY sale_date DESC"
    df = pd.read_sql_query(query, conn)
    df.to_csv('sales_full_data.csv', index=False)
    print("✓ Exported full data to: sales_full_data.csv")
    
    # Export summary by product
    query = """
        SELECT 
            product,
            category,
            SUM(quantity) AS total_quantity,
            SUM(quantity * price) AS total_revenue,
            COUNT(*) AS num_transactions
        FROM sales
        GROUP BY product, category
        ORDER BY total_revenue DESC
    """
    df = pd.read_sql_query(query, conn)
    df.to_csv('sales_summary_by_product.csv', index=False)
    print("✓ Exported product summary to: sales_summary_by_product.csv")

# ==========================================
# MAIN FUNCTION
# ==========================================

def main():
    """Main execution function"""
    print("\n" + "=" * 50)
    print("SALES DATA ANALYSIS WITH SQLITE")
    print("=" * 50)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    try:
        # Step 1: Create database
        conn = create_database()
        
        # Step 2: Insert sample data
        insert_sample_data(conn)
        
        # Step 3: Run queries
        df1, df2, df3, df4 = run_basic_queries(conn)
        
        # Step 4: Display summary
        display_summary_statistics(conn)
        
        # Step 5: Create visualizations
        create_visualizations(df1, df2, df3, df4)
        
        # Step 6: Export to CSV
        export_to_csv(conn)
        
        # Close connection
        conn.close()
        
        print("\n" + "=" * 50)
        print("✅ ANALYSIS COMPLETE!")
        print("=" * 50)
        print("\n📂 Files created:")
        print("  • sales_data.db - SQLite database")
        print("  • sales_dashboard.png - Main dashboard")
        print("  • revenue_by_product.png - Product revenue chart")
        print("  • quantity_by_product.png - Product quantity chart")
        print("  • sales_full_data.csv - Full data export")
        print("  • sales_summary_by_product.csv - Product summary")
        
        print(f"\n✓ Finished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")
        import traceback
        traceback.print_exc()

# ==========================================
# RUN THE SCRIPT
# ==========================================

if __name__ == "__main__":
    main()
