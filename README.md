# Zepto Inventory Data Analysis

## Project Overview
This project simulates an inventory analysis for a quick-commerce company (like Zepto/Swiggy). It analyzes 10,000+ records to uncover pricing trends, discount patterns, and stock optimization opportunities using SQL and Python.

## Key Features
* **Synthetic Data Generation:** Uses `Faker` to create a realistic 10,000-row inventory dataset (Groceries, Electronics, Snacks).
* **Automated ETL:** Python scripts load raw CSV data into a MySQL database.
* **SQL Analytics:** Performs complex queries to identify:
    * Top performing categories by revenue.
    * Heavily discounted products.
    * Overstock alerts (High Stock + High Discount).

## Technologies Used
* Python 3.x
* MySQL Server
* Pandas (Data Analysis)
* SQLAlchemy (Database Connection)
* Faker (Data Simulation)

## How to Run
1.  Install dependencies: `pip install -r requirements.txt`
2.  Set up `.env` with MySQL credentials.
3.  Generate data: `python generate_data.py`
4.  Load database: `python db_loader.py`
5.  Run analysis: `python analysis.py`