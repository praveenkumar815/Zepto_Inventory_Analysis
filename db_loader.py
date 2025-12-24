import pandas as pd
from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

# Load password from .env
load_dotenv()

# Database Config
DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASSWORD")
DB_NAME = "zepto_db"

def init_database():
    """Creates the database and table if they don't exist."""
    
    # 1. Connect to MySQL Server (no specific DB yet)
    connection_str = f"mysql+mysqlconnector://{DB_USER}:{DB_PASS}@{DB_HOST}"
    engine = create_engine(connection_str)
    
    with engine.connect() as conn:
        # Create Database
        conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}"))
        print(f"✅ Database '{DB_NAME}' is ready.")
        
        # Select the Database
        conn.execute(text(f"USE {DB_NAME}"))
        
        # Create Table (Drop if exists to start fresh)
        conn.execute(text("DROP TABLE IF EXISTS inventory"))
        
        create_table_query = """
        CREATE TABLE inventory (
            product_id INT PRIMARY KEY,
            product_name VARCHAR(255),
            category VARCHAR(100),
            price FLOAT,
            discount_percent INT,
            final_price FLOAT,
            stock_quantity INT,
            supplier VARCHAR(100)
        );
        """
        conn.execute(text(create_table_query))
        print("✅ Table 'inventory' created successfully.")

def load_data():
    """Reads CSV and uploads to MySQL."""
    print("🚀 Loading data into MySQL (this may take a few seconds)...")
    
    # Connect directly to the zepto_db
    connection_str = f"mysql+mysqlconnector://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"
    engine = create_engine(connection_str)
    
    # Read CSV
    df = pd.read_csv("zepto_inventory.csv")
    
    # Upload to SQL (magic command!)
    # if_exists='append' means we add data to the table we just created
    df.to_sql('inventory', con=engine, if_exists='append', index=False)
    
    print(f"✅ Success! {len(df)} rows loaded into MySQL.")

if __name__ == "__main__":
    try:
        init_database()
        load_data()
    except Exception as e:
        print(f"❌ Error: {e}")