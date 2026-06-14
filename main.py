import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create a local SQLite database (no MySQL setup needed for the project)
conn = sqlite3.connect("ecommerce_analysis.db")
cursor = conn.cursor()

# Create tables
cursor.executescript("""
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS products;

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    city TEXT,
    signup_date TEXT
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    price REAL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    order_date TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);
""")

# Seed data
import random
from datetime import datetime, timedelta
random.seed(42)

cities = ["Tbilisi", "Batumi", "Kutaisi", "Rustavi"]
categories = ["Electronics", "Clothing", "Food", "Books", "Sports"]

customers = [(i, f"Customer_{i}", random.choice(cities),
              (datetime(2023,1,1) + timedelta(days=random.randint(0,300))).strftime("%Y-%m-%d"))
             for i in range(1, 201)]

products = [(i, f"Product_{i}", random.choice(categories),
             round(random.uniform(10, 500), 2))
            for i in range(1, 51)]

orders = [(i, random.randint(1,200), random.randint(1,50),
           random.randint(1,5),
           (datetime(2023,1,1) + timedelta(days=random.randint(0,364))).strftime("%Y-%m-%d"))
          for i in range(1, 1001)]

cursor.executemany("INSERT INTO customers VALUES (?,?,?,?)", customers)
cursor.executemany("INSERT INTO products VALUES (?,?,?,?)", products)
cursor.executemany("INSERT INTO orders VALUES (?,?,?,?,?)", orders)
conn.commit()

# --- SQL Query 1: Revenue by category ---
query1 = """
    SELECT 
        p.category,
        SUM(o.quantity * p.price) AS total_revenue,
        COUNT(o.order_id) AS total_orders
    FROM orders o
    JOIN products p ON o.product_id = p.product_id
    GROUP BY p.category
    ORDER BY total_revenue DESC
"""
df_category = pd.read_sql_query(query1, conn)

plt.figure(figsize=(10, 5))
sns.barplot(data=df_category, x="category", y="total_revenue", palette="Blues_r")
plt.title("Revenue by Product Category", fontsize=16)
plt.xlabel("Category")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("revenue_by_category.png")
plt.show()

# --- SQL Query 2: Top 10 customers by spend ---
query2 = """
    SELECT 
        c.name,
        c.city,
        SUM(o.quantity * p.price) AS total_spent,
        COUNT(o.order_id) AS num_orders
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN products p ON o.product_id = p.product_id
    GROUP BY c.customer_id
    ORDER BY total_spent DESC
    LIMIT 10
"""
df_customers = pd.read_sql_query(query2, conn)

plt.figure(figsize=(12, 5))
sns.barplot(data=df_customers, x="name", y="total_spent", palette="Oranges_r")
plt.title("Top 10 Customers by Total Spend", fontsize=16)
plt.xticks(rotation=45, ha="right")
plt.xlabel("Customer")
plt.ylabel("Total Spent ($)")
plt.tight_layout()
plt.savefig("top_customers.png")
plt.show()

# --- SQL Query 3: Monthly order trend ---
query3 = """
    SELECT 
        strftime('%Y-%m', order_date) AS month,
        COUNT(order_id) AS num_orders,
        SUM(quantity * price) AS revenue
    FROM orders o
    JOIN products p ON o.product_id = p.product_id
    GROUP BY month
    ORDER BY month
"""
df_monthly = pd.read_sql_query(query3, conn)

fig, ax1 = plt.subplots(figsize=(14, 5))
ax2 = ax1.twinx()
ax1.plot(df_monthly["month"], df_monthly["num_orders"], color="#2196F3", marker="o", label="Orders")
ax2.plot(df_monthly["month"], df_monthly["revenue"], color="#FF9800", marker="s", label="Revenue")
ax1.set_xlabel("Month")
ax1.set_ylabel("Number of Orders", color="#2196F3")
ax2.set_ylabel("Revenue ($)", color="#FF9800")
plt.title("Monthly Orders and Revenue Trend", fontsize=16)
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_trend.png")
plt.show()

print("=== E-commerce Summary ===")
summary = pd.read_sql_query("""
    SELECT 
        COUNT(DISTINCT customer_id) as unique_customers,
        COUNT(order_id) as total_orders,
        ROUND(SUM(quantity * price), 2) as total_revenue,
        ROUND(AVG(quantity * price), 2) as avg_order_value
    FROM orders o JOIN products p ON o.product_id = p.product_id
""", conn)
print(summary.to_string(index=False))
conn.close()