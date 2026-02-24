# 📖 SQL Query Reference Guide

Complete reference of all SQL queries used in this project.

## Table of Contents
1. [Basic SELECT Queries](#basic-select-queries)
2. [Aggregation Queries](#aggregation-queries)
3. [Grouping and Sorting](#grouping-and-sorting)
4. [Date Queries](#date-queries)
5. [Advanced Queries](#advanced-queries)

---

## Basic SELECT Queries

### View All Data
```sql
SELECT * FROM sales;
```
**Purpose**: Retrieve all columns and all rows from the sales table.

### View Specific Columns
```sql
SELECT product, quantity, price 
FROM sales;
```
**Purpose**: Retrieve only specific columns.

### View First N Records
```sql
SELECT * FROM sales 
LIMIT 10;
```
**Purpose**: Get the first 10 records (useful for previewing data).

### View with Calculated Column
```sql
SELECT 
    product,
    quantity,
    price,
    quantity * price AS total_value
FROM sales;
```
**Purpose**: Create a calculated column for total value of each sale.

---

## Aggregation Queries

### Total Revenue
```sql
SELECT SUM(quantity * price) AS total_revenue
FROM sales;
```
**Purpose**: Calculate total revenue across all sales.  
**Output**: Single value (total revenue)

### Total Quantity Sold
```sql
SELECT SUM(quantity) AS total_quantity
FROM sales;
```
**Purpose**: Count total items sold.

### Average Sale Value
```sql
SELECT AVG(quantity * price) AS avg_sale_value
FROM sales;
```
**Purpose**: Calculate average revenue per transaction.

### Count Transactions
```sql
SELECT COUNT(*) AS total_transactions
FROM sales;
```
**Purpose**: Count total number of sales records.

### Multiple Aggregations
```sql
SELECT 
    COUNT(*) AS total_transactions,
    SUM(quantity) AS total_items_sold,
    SUM(quantity * price) AS total_revenue,
    AVG(quantity * price) AS avg_sale_value,
    MIN(sale_date) AS first_sale,
    MAX(sale_date) AS last_sale
FROM sales;
```
**Purpose**: Get comprehensive summary statistics in one query.

---

## Grouping and Sorting

### Sales by Product
```sql
SELECT 
    product,
    SUM(quantity) AS total_quantity,
    SUM(quantity * price) AS total_revenue,
    COUNT(*) AS num_transactions
FROM sales
GROUP BY product
ORDER BY total_revenue DESC;
```
**Purpose**: Aggregate sales data by each product, sorted by revenue.

**Key Concepts**:
- `GROUP BY product` - Groups all rows with same product together
- `SUM(quantity)` - Adds up quantities within each group
- `ORDER BY ... DESC` - Sorts from highest to lowest

### Sales by Category
```sql
SELECT 
    category,
    SUM(quantity) AS total_quantity,
    SUM(quantity * price) AS total_revenue,
    COUNT(*) AS num_transactions
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;
```
**Purpose**: Aggregate by product category.

### Sales by Region
```sql
SELECT 
    region,
    SUM(quantity * price) AS total_revenue,
    COUNT(*) AS num_transactions,
    AVG(quantity * price) AS avg_sale_value
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;
```
**Purpose**: Compare performance across different regions.

### Sales by Salesperson
```sql
SELECT 
    sales_person,
    SUM(quantity * price) AS total_revenue,
    COUNT(*) AS num_sales,
    AVG(quantity * price) AS avg_sale_value
FROM sales
GROUP BY sales_person
ORDER BY total_revenue DESC;
```
**Purpose**: Rank salespeople by performance.

---

## Date Queries

### Sales by Date
```sql
SELECT 
    sale_date,
    COUNT(*) AS num_sales,
    SUM(quantity * price) AS daily_revenue
FROM sales
GROUP BY sale_date
ORDER BY sale_date;
```
**Purpose**: Daily sales totals.

### Recent Sales (Last 30 Days)
```sql
SELECT *
FROM sales
WHERE sale_date >= date('now', '-30 days')
ORDER BY sale_date DESC;
```
**Purpose**: Filter for recent transactions.

### Sales by Month
```sql
SELECT 
    strftime('%Y-%m', sale_date) AS month,
    COUNT(*) AS num_sales,
    SUM(quantity * price) AS monthly_revenue
FROM sales
GROUP BY month
ORDER BY month;
```
**Purpose**: Aggregate sales by month.

### Sales by Day of Week
```sql
SELECT 
    strftime('%w', sale_date) AS day_of_week,
    CASE strftime('%w', sale_date)
        WHEN '0' THEN 'Sunday'
        WHEN '1' THEN 'Monday'
        WHEN '2' THEN 'Tuesday'
        WHEN '3' THEN 'Wednesday'
        WHEN '4' THEN 'Thursday'
        WHEN '5' THEN 'Friday'
        WHEN '6' THEN 'Saturday'
    END AS day_name,
    COUNT(*) AS num_sales,
    SUM(quantity * price) AS revenue
FROM sales
GROUP BY day_of_week
ORDER BY day_of_week;
```
**Purpose**: Find which days have most sales.

---

## Advanced Queries

### Top 5 Best-Selling Products
```sql
SELECT 
    product,
    SUM(quantity) AS total_quantity
FROM sales
GROUP BY product
ORDER BY total_quantity DESC
LIMIT 5;
```
**Purpose**: Find top products by quantity sold.

### Products with Revenue Above Average
```sql
SELECT 
    product,
    SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
HAVING revenue > (
    SELECT AVG(product_revenue)
    FROM (
        SELECT SUM(quantity * price) AS product_revenue
        FROM sales
        GROUP BY product
    )
)
ORDER BY revenue DESC;
```
**Purpose**: Find above-average performing products.

### Sales by Product and Region
```sql
SELECT 
    product,
    region,
    SUM(quantity) AS total_quantity,
    SUM(quantity * price) AS total_revenue
FROM sales
GROUP BY product, region
ORDER BY product, total_revenue DESC;
```
**Purpose**: Break down product performance by region.

### Average Transaction Value by Category
```sql
SELECT 
    category,
    AVG(quantity * price) AS avg_transaction_value,
    MIN(quantity * price) AS min_transaction,
    MAX(quantity * price) AS max_transaction
FROM sales
GROUP BY category;
```
**Purpose**: Understand transaction size by category.

### Sales Trend (Running Total)
```sql
SELECT 
    sale_date,
    quantity * price AS daily_sale,
    SUM(quantity * price) OVER (
        ORDER BY sale_date
    ) AS running_total
FROM sales
ORDER BY sale_date;
```
**Purpose**: Calculate cumulative revenue over time.  
**Note**: Window functions (OVER) require SQLite 3.25.0+

---

## Query Patterns Explained

### The GROUP BY Pattern
```
SELECT 
    [column_to_group_by],
    [aggregate_function(column)]
FROM table
GROUP BY [column_to_group_by]
```

**Example**:
```sql
SELECT product, SUM(quantity)
FROM sales
GROUP BY product
```

### The WHERE vs HAVING Pattern

**WHERE** - Filters rows BEFORE grouping:
```sql
SELECT product, SUM(quantity)
FROM sales
WHERE price > 100  -- Filter individual rows
GROUP BY product
```

**HAVING** - Filters groups AFTER aggregation:
```sql
SELECT product, SUM(quantity) AS total_qty
FROM sales
GROUP BY product
HAVING total_qty > 50  -- Filter aggregated results
```

### The Subquery Pattern
```sql
SELECT *
FROM table
WHERE column > (
    SELECT AVG(column)
    FROM table
)
```

**Example**:
```sql
SELECT product, quantity * price AS revenue
FROM sales
WHERE quantity * price > (
    SELECT AVG(quantity * price)
    FROM sales
)
```

---

## Common SQL Functions Used

### Aggregate Functions
- `SUM(column)` - Add up all values
- `AVG(column)` - Calculate average
- `COUNT(*)` - Count rows
- `MIN(column)` - Find minimum value
- `MAX(column)` - Find maximum value

### Date Functions
- `date('now')` - Current date
- `date('now', '-30 days')` - 30 days ago
- `strftime('%Y-%m', date)` - Format date as YYYY-MM
- `strftime('%w', date)` - Day of week (0-6)

### String Functions
- `||` - Concatenate strings
- `UPPER(column)` - Convert to uppercase
- `LOWER(column)` - Convert to lowercase
- `LENGTH(column)` - String length

---

## Practice Exercises

Try writing queries to answer these questions:

### Beginner
1. Find all sales in the 'North' region
2. List products that cost more than $100
3. Count how many sales each salesperson made

### Intermediate
4. Find the total revenue for Electronics category
5. Calculate average quantity per transaction by product
6. List regions with more than 10 transactions

### Advanced
7. Find the month with highest revenue
8. Identify products sold in all regions
9. Calculate percentage of total revenue by category

---

## SQL Best Practices

1. **Use Meaningful Aliases**
   ```sql
   SELECT SUM(quantity * price) AS total_revenue  -- Good
   SELECT SUM(quantity * price) AS sum            -- Bad
   ```

2. **Format for Readability**
   ```sql
   -- Good
   SELECT 
       product,
       SUM(quantity) AS total_qty
   FROM sales
   GROUP BY product
   
   -- Avoid
   SELECT product, SUM(quantity) AS total_qty FROM sales GROUP BY product
   ```

3. **Use Comments**
   ```sql
   -- Calculate total revenue by product
   SELECT product, SUM(quantity * price) AS revenue
   FROM sales
   GROUP BY product
   ```

4. **Order Columns Logically**
   - Grouping columns first
   - Then aggregations
   - Then calculations

5. **Always Close Connections**
   ```python
   conn.close()
   ```

---

## Query Performance Tips

1. **Use LIMIT for Testing**
   ```sql
   SELECT * FROM sales LIMIT 10;
   ```

2. **Select Only Needed Columns**
   ```sql
   SELECT product, revenue FROM sales  -- Good
   SELECT * FROM sales                 -- If you need all columns
   ```

3. **Use Indexes** (for larger databases)
   ```sql
   CREATE INDEX idx_product ON sales(product);
   CREATE INDEX idx_date ON sales(sale_date);
   ```

---

**Happy Querying! 📊**
