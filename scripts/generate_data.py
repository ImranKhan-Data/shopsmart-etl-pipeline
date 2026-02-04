import csv
import random

filename = "messy_sales_data.csv"
print(f"Generating {filename}...")

# Missing "Munich" to simulate null data
cities = ["Hamburg", "Berlin", "Frankfurt", None] 
products = ["Laptop", "Mouse", "Monitor", "Keyboard", "HDMI Cable"]

with open(filename, "w", newline="") as f:
    writer = csv.writer(f)
    # Header
    writer.writerow(["order_id", "product_name", "price", "city", "date"])
    
    for i in range(100):
        # 1. Normal Row
        row = [
            1000 + i, 
            random.choice(products), 
            round(random.uniform(10.0, 500.0), 2),
            random.choice(cities),
            "2026-02-04"
        ]
        
        # 2. Add ERRORS (The "Mess")
        # Error: Duplicate Rows (5% chance)
        if random.random() < 0.05: 
            writer.writerow(row) 
            
        # Error: Missing Price (2% chance)
        if random.random() < 0.02:
            row[2] = "" 
            
        writer.writerow(row)

print("✅ Data Generated! Upload 'messy_sales_data.csv' to S3 'raw_zone'.")