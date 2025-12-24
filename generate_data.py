import pandas as pd
import random
from faker import Faker

# Initialize Faker
fake = Faker()

# Configuration
NUM_RECORDS = 10000 
OUTPUT_FILE = "zepto_inventory.csv"

# Zepto-style categories
CATEGORIES = {
    'Dairy & Bread': ['Milk', 'Curd', 'Cheese', 'Butter', 'Bread', 'Eggs'],
    'Fruits & Vegetables': ['Banana', 'Onion', 'Potato', 'Tomato', 'Apple', 'Spinach'],
    'Snacks': ['Chips', 'Biscuits', 'Namkeen', 'Popcorn', 'Chocolate'],
    'Beverages': ['Cola', 'Juice', 'Soda', 'Energy Drink', 'Water'],
    'Instant Food': ['Noodles', 'Pasta', 'Soup', 'Ready Mix', 'Fries'],
    'Cleaning': ['Detergent', 'Soap', 'Cleaner', 'Tissues', 'Air Freshener']
}

def generate_data():
    print(f"🚀 Generating {NUM_RECORDS} records...")
    data = []
    
    for i in range(1, NUM_RECORDS + 1):
        # Pick category and product
        category = random.choice(list(CATEGORIES.keys()))
        product_base = random.choice(CATEGORIES[category])
        
        # Create details
        brand = fake.company()
        weight = random.choice(['100g', '200g', '500g', '1kg', '1L'])
        product_name = f"{brand} {product_base} {weight}"
        
        # Price and Stock Logic
        base_price = round(random.uniform(20, 500), 2)
        stock_quantity = random.randint(0, 500)
        
        # Discount Logic: High stock = High discount
        if stock_quantity > 400:
            discount_percent = random.choice([10, 15, 20])
        elif stock_quantity < 50:
            discount_percent = 0
        else:
            discount_percent = random.choice([0, 5])
            
        final_price = round(base_price * (1 - discount_percent/100), 2)
        
        record = {
            'product_id': i,
            'product_name': product_name,
            'category': category,
            'price': base_price,
            'discount_percent': discount_percent,
            'final_price': final_price,
            'stock_quantity': stock_quantity,
            'supplier': fake.company()
        }
        data.append(record)
        
    # Save to CSV
    pd.DataFrame(data).to_csv(OUTPUT_FILE, index=False)
    print(f"✅ Success! Created {OUTPUT_FILE} with 10,000 rows.")

if __name__ == "__main__":
    generate_data()