📊 Retail Sales & Inventory Management System

🧾 Project Overview
This project is a Python-based Retail Sales and Inventory Management system that automates data processing using an ETL (Extract, Transform, Load) pipeline.

It reads raw retail sales data from CSV files, cleans and validates the data, and stores it into a MySQL database for further analysis and reporting.

The goal is to efficiently manage retail sales data and generate structured, analysis-ready datasets.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🚀 Features

-  Extract data from CSV files
-  Clean and preprocess raw data (remove duplicates, handle missing values)
-  Validate data before loading into database
-  Load processed data into MySQL database
- 📊 Perform basic SQL analysis on sales data
- Logging system to track ETL execution status

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

#🛠 Tech Stack

Language:Python  

Libraries:
- pandas → Data manipulation
- numpy → Numerical operations
- sqlalchemy → Database connection
- mysql-connector-python → MySQL integration

Database: MySQL  

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## 📂 Project Structure
Retail_Sales_Inventory_System
│
├── etl.py # Main ETL pipeline script
├── dataset.csv # Raw retail dataset
├── logger.txt # Logs for ETL execution
├── README.md # Project documentation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## 🔄 How It Works

1. Data Extraction
- Load dataset from CSV file using Pandas

2. Data Transformation
- Remove duplicate records
- Handle missing values
- Format and clean data for consistency

3. Data Validation
- Check for null values
- Ensure data integrity before loading

4. Data Loading
- Insert cleaned data into MySQL database using Python

5. Logging
- Store execution logs in `logger.txt`

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## 🧮 Sample SQL Queries
-- Total monthly sales
SELECT MONTH(order_date) AS month,
       SUM(total_amount) AS revenue
FROM orders
GROUP BY MONTH(order_date);

-- Top customers
SELECT customer_id,
       SUM(total_amount) AS total_spent
FROM orders
GROUP BY customer_id
ORDER BY total_spent DESC;

-- Best selling products
SELECT product_id,
       SUM(quantity) AS total_quantity_sold
FROM orders
GROUP BY product_id
ORDER BY total_quantity_sold DESC;

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 Output
Cleaned data stored in MySQL database
Logs generated in logger.txt
SQL queries used for business insights

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 Possible Improvements
Add error handling and exception management
Automate ETL pipeline using scheduler (cron/Task Scheduler)
Build dashboard using Power BI / Tableau
Deploy database on cloud (AWS / GCP)
Add real-time data processing

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

👤 Author
[Ankita Gunjal]
📧 Email: [gunjalankita1@gmail.com]
🔗 GitHub: https://github.com/Ankitagunjal29
