🛒 E-Commerce SQL Analysis

An end-to-end data analysis pipeline combining SQL queries and Python to analyze 1,000 e-commerce orders across 200 customers and 50 products — extracting revenue insights, customer segmentation, and monthly trends.


📌 Project Overview

This project demonstrates a workflow that data analysts use daily: writing SQL to query a relational database, loading results into Pandas for further processing, and visualizing the findings with Matplotlib and Seaborn.

The analysis covers category-level revenue breakdowns, top customer identification, and monthly order/revenue trends — the kind of insights an e-commerce business would use for inventory planning, marketing targeting, and performance reporting.


🛠️ Tools & Technologies

ToolPurposePython 3Core languageSQLiteRelational database (via sqlite3)SQLData querying with JOINs, GROUP BY, aggregationsPandasLoading SQL results and data manipulationMatplotlibDual-axis trend chartsSeabornBar chart visualizations


🗄️ Database Schema

sqlcustomers (customer_id, name, city, signup_date)
     │
     └──► orders (order_id, customer_id, product_id, quantity, order_date)
                                              │
                                              └──► products (product_id, name, category, price)

The pipeline builds this schema programmatically, seeds it with realistic data, and runs analytical queries across all three joined tables.


📊 Key Findings


Electronics and Sports generate the highest revenue despite similar order volumes — driven by higher average price points
Top 10 customers account for a disproportionate share of total spend — a classic Pareto pattern useful for loyalty program targeting
Monthly order volume and revenue move together, with slight divergences indicating periods of higher-value purchases
