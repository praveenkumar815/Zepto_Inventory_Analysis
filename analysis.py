import pandas as pd
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

# Load credentials
load_dotenv()

def get_connection():
    """Connects to the Zepto Database"""
    return create_engine(f"mysql+mysqlconnector://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}/zepto_db")

def analyze_inventory():
    engine = get_connection()
    print("--- 📊 Starting Zepto Inventory Analysis ---\n")

    # 1. Category Performance (Value & Volume)
    # Business Logic: Helps Swiggy/Zepto know which categories are most valuable.
    query_category = """
    SELECT 
        category, 
        COUNT(product_id) as total_products,
        SUM(stock_quantity) as total_stock,
        ROUND(AVG(price), 2) as avg_price,
        ROUND(SUM(stock_quantity * final_price), 2) as total_inventory_value
    FROM inventory
    GROUP BY category
    ORDER BY total_inventory_value DESC;
    """
    df_category = pd.read_sql(query_category, engine)
    print("✅ Insight 1: Category Performance (Top 3 by Value)")
    print(df_category.head(3))
    print("\n" + "-"*50 + "\n")

    # 2. Discount Patterns
    # Business Logic: Identifies which categories are driving sales through discounts.
    query_discounts = """
    SELECT 
        category,
        ROUND(AVG(discount_percent), 1) as avg_discount,
        MAX(discount_percent) as max_discount
    FROM inventory
    GROUP BY category
    ORDER BY avg_discount DESC;
    """
    df_discounts = pd.read_sql(query_discounts, engine)
    print("✅ Insight 2: High Discount Categories")
    print(df_discounts.head())
    print("\n" + "-"*50 + "\n")

    # 3. Inventory Optimization (Overstock Alert)
    # Business Logic: Finds items with HIGH stock (>300) that are already discounted.
    # These are "problem products" that need a flash sale.
    query_optimization = """
    SELECT 
        product_name,
        category,
        stock_quantity,
        discount_percent,
        final_price
    FROM inventory
    WHERE stock_quantity > 300 AND discount_percent > 10
    ORDER BY stock_quantity DESC
    LIMIT 5;
    """
    df_opt = pd.read_sql(query_optimization, engine)
    print("✅ Insight 3: Critical Overstock Alerts (Recommend Flash Sale)")
    print(df_opt)
    
    # Save the full category report for Power BI/Excel
    df_category.to_csv("category_performance_report.csv", index=False)
    print(f"\n📄 Saved full report to 'category_performance_report.csv'")

if __name__ == "__main__":
    analyze_inventory()