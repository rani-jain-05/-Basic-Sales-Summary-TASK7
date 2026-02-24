# 📊 Sales Data Analysis with SQLite and Python

A complete tutorial project demonstrating how to use SQLite databases with Python for data analysis and visualization.

## 🎯 Project Overview

This project teaches you how to:
- Create and manage SQLite databases in Python
- Write SQL queries to analyze data
- Use pandas for data manipulation
- Create visualizations with matplotlib
- Export results to CSV files

## 📦 Files Included

### Python Scripts
1. **sales_analysis.py** - Complete analysis with all features
2. **simple_analysis.py** - Beginner-friendly simplified version
3. **sales_analysis.ipynb** - Jupyter Notebook with step-by-step cells

### Generated Files
4. **sales_data.db** - SQLite database with sample data
5. **sales_dashboard.png** - Comprehensive 4-chart dashboard
6. **revenue_by_product.png** - Detailed product revenue chart
7. **quantity_by_product.png** - Product quantities chart
8. **sales_full_data.csv** - Complete data export
9. **sales_summary_by_product.csv** - Product summary export

## 🚀 Quick Start

### Prerequisites
```bash
pip install pandas matplotlib sqlite3
```

### Run the Analysis
```bash
# Option 1: Run complete analysis
python sales_analysis.py

# Option 2: Run simple version
python simple_analysis.py

# Option 3: Open Jupyter Notebook
jupyter notebook sales_analysis.ipynb
```

## 📖 What You'll Learn

### 1. SQLite Database Basics
```python
import sqlite3

# Connect to database (creates if doesn't exist)
conn = sqlite3.connect('sales_data.db')

# Create a cursor
cursor = conn.cursor()

# Execute SQL
cursor.execute('CREATE TABLE sales (...)')
```

### 2. SQL Queries
```sql
-- Basic aggregation
SELECT 
    product,
    SUM(quantity) AS total_qty,
    SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
ORDER BY revenue DESC
```

### 3. Using Pandas
```python
import pandas as pd

# Load SQL query results into DataFrame
df = pd.read_sql_query(query, conn)

# Display results
print(df)
```

### 4. Creating Visualizations
```python
import matplotlib.pyplot as plt

# Simple bar chart
plt.bar(df['product'], df['revenue'])
plt.xlabel('Product')
plt.ylabel('Revenue')
plt.show()
```

## 🗄️ Database Schema

The `sales` table contains:

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key (auto-increment) |
| product | TEXT | Product name |
| category | TEXT | Product category |
| quantity | INTEGER | Quantity sold |
| price | REAL | Unit price |
| sale_date | DATE | Date of sale |
| region | TEXT | Sales region |
| sales_person | TEXT | Salesperson name |

## 📊 Sample Data

The database includes 50 sales records with:
- **10 products** across 3 categories:
  - Electronics (Laptop, Mouse, Keyboard, Monitor)
  - Furniture (Desk Chair, Standing Desk, Desk Lamp)
  - Office Supplies (Notebook, Pen Set, Printer Paper)
- **5 regions**: North, South, East, West, Central
- **5 sales people**: Alice, Bob, Carol, David, Emma
- **Date range**: Last 90 days

## 🔍 Analysis Examples

### Total Revenue by Product
```python
query = """
    SELECT 
        product,
        SUM(quantity * price) AS revenue
    FROM sales
    GROUP BY product
"""
df = pd.read_sql_query(query, conn)
```

### Sales by Category
```python
query = """
    SELECT 
        category,
        COUNT(*) AS num_sales,
        SUM(quantity * price) AS revenue
    FROM sales
    GROUP BY category
"""
df = pd.read_sql_query(query, conn)
```

### Top Performing Salesperson
```python
query = """
    SELECT 
        sales_person,
        SUM(quantity * price) AS total_revenue
    FROM sales
    GROUP BY sales_person
    ORDER BY total_revenue DESC
"""
df = pd.read_sql_query(query, conn)
```

## 📈 Visualizations Created

### 1. Comprehensive Dashboard
4-chart dashboard showing:
- Top 10 products by revenue (horizontal bar chart)
- Revenue by category (bar chart)
- Revenue distribution by region (pie chart)
- Sales person performance (bar chart)

### 2. Product Revenue Chart
Detailed horizontal bar chart showing revenue for all products with value labels.

### 3. Quantity Chart
Bar chart showing total quantities sold for each product.

## 🎓 Learning Outcomes

After completing this project, you'll understand:

1. **Database Operations**
   - Creating SQLite databases
   - Creating tables with proper schema
   - Inserting data programmatically
   - Querying data with SQL

2. **SQL Skills**
   - SELECT statements
   - GROUP BY aggregations
   - ORDER BY sorting
   - Aggregate functions (SUM, COUNT, AVG)
   - Calculated columns (quantity * price)

3. **Python Data Analysis**
   - Using pandas DataFrames
   - Converting SQL results to DataFrames
   - Data manipulation and display
   - Exporting to CSV

4. **Data Visualization**
   - Creating bar charts
   - Creating pie charts
   - Customizing chart appearance
   - Adding labels and formatting
   - Saving charts as images

5. **Best Practices**
   - Organizing code with functions
   - Commenting and documentation
   - Error handling
   - Closing database connections
   - Creating reproducible analysis

## 🛠️ Customization

### Add Your Own Data
```python
# Modify the products list
products = [
    ('Your Product', 'Category', 99.99),
    # Add more products...
]

# Adjust number of records
for i in range(100):  # Change 50 to 100
    # Data generation code...
```

### Create Custom Queries
```python
# Example: Sales in last 30 days
query = """
    SELECT *
    FROM sales
    WHERE sale_date >= date('now', '-30 days')
"""
```

### Modify Charts
```python
# Change colors
plt.bar(df['product'], df['revenue'], color='coral')

# Change size
plt.figure(figsize=(15, 8))

# Add grid
plt.grid(axis='y', alpha=0.3)
```

## 🧪 Testing Different Scenarios

### Scenario 1: Product Performance
Run queries to find:
- Best-selling product
- Highest revenue product
- Most frequently sold product

### Scenario 2: Regional Analysis
Compare performance across regions:
- Which region generates most revenue?
- Which region has most transactions?
- Average sale value by region

### Scenario 3: Time-Based Analysis
Analyze trends over time:
- Sales by month
- Sales by week
- Busiest sales days

## 📝 Step-by-Step Tutorial

### Beginner Version (simple_analysis.py)
Perfect for learning the basics:
1. Connect to database ✓
2. Run one simple query ✓
3. Display results ✓
4. Create basic bar chart ✓

### Advanced Version (sales_analysis.py)
Complete analysis with:
1. Database creation ✓
2. Data insertion ✓
3. Multiple queries ✓
4. Summary statistics ✓
5. Multiple visualizations ✓
6. CSV exports ✓

### Interactive Version (sales_analysis.ipynb)
Jupyter Notebook with:
- Step-by-step cells
- Explanatory markdown
- Interactive outputs
- Easy experimentation

## 💡 Tips for Learning

1. **Start Simple**
   - Run `simple_analysis.py` first
   - Understand each line of code
   - Experiment with small changes

2. **Read the SQL**
   - Study each query carefully
   - Try modifying SELECT columns
   - Add different WHERE conditions

3. **Explore the Data**
   - Open the CSV files
   - Look at the database in DB Browser
   - Count records manually

4. **Modify Visualizations**
   - Change colors and styles
   - Add titles and labels
   - Try different chart types

5. **Add Features**
   - Create new queries
   - Add more charts
   - Export additional reports

## 🔧 Troubleshooting

### Database Locked Error
```python
# Solution: Close previous connection
conn.close()
```

### Module Not Found
```bash
# Install missing packages
pip install pandas matplotlib
```

### Charts Not Displaying
```python
# Add this at the end
plt.show()
```

### Permission Error
```bash
# Run with appropriate permissions
# Or change output directory
```

## 📚 Additional Resources

- **SQLite Documentation**: https://www.sqlite.org/docs.html
- **Pandas Documentation**: https://pandas.pydata.org/docs/
- **Matplotlib Gallery**: https://matplotlib.org/stable/gallery/
- **SQL Tutorial**: https://www.w3schools.com/sql/

## 🎯 Next Steps

After mastering this project:
1. Add more complex queries (JOIN operations)
2. Implement time-series analysis
3. Add statistical calculations
4. Create interactive dashboards with Plotly
5. Build a web interface with Flask
6. Connect to real databases (PostgreSQL, MySQL)

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to modify and extend this project for your learning!

---

**Happy Learning! 📊🐍**
