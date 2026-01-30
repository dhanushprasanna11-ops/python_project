import csv
import random
from datetime import datetime, timedelta

def generate_data(num_records=1000):
    # Format: (Product Name, Min Price, Max Price, Possible Materials)
    products = {
        'Electronics': [
            ('Laptop', 800, 1500, ['Aluminum', 'Plastic']),
            ('Smartphone', 500, 1000, ['Glass', 'Aluminum', 'Plastic']),
            ('Headphones', 50, 200, ['Plastic', 'Metal', 'Composite']),
            ('Monitor', 150, 400, ['Plastic', 'Glass']),
            ('Keyboard', 30, 100, ['Plastic', 'Metal'])
        ],
        'Home & Kitchen': [
            ('Blender', 40, 100, ['Plastic', 'Glass', 'Stainless Steel']),
            ('Coffee Maker', 30, 150, ['Plastic', 'Stainless Steel']),
            ('Toaster', 20, 50, ['Plastic', 'Stainless Steel', 'Metal']),
            ('Microwave', 80, 200, ['Metal', 'Plastic']),
            ('Ceramic Pot', 20, 60, ['Ceramic', 'Clay'])
        ],
        'Clothing': [
            ('T-Shirt', 15, 35, ['Cotton', 'Polyester', 'Blend']),
            ('Jeans', 40, 80, ['Denim', 'Cotton']),
            ('Jacket', 60, 150, ['Leather', 'Polyester', 'Nylon']),
            ('Sneakers', 50, 120, ['Canvas', 'Leather', 'Synthetic'])
        ]
    }
    
    regions = ['North', 'South', 'East', 'West']
    payment_methods = ['Credit Card', 'PayPal', 'Debit Card', 'Bank Transfer']
    
    data = []
    start_date = datetime.now() - timedelta(days=730) # Past 2 years
    
    print(f"Generating {num_records} records...")
    
    for i in range(num_records):
        date = start_date + timedelta(days=random.randint(0, 730))
        date_str = date.strftime('%Y-%m-%d')
        
        category = random.choice(list(products.keys()))
        product_info = random.choice(products[category])
        
        product_name = product_info[0]
        min_price = product_info[1]
        max_price = product_info[2]
        materials = product_info[3]
        
        material = random.choice(materials)
        unit_price = round(random.uniform(min_price, max_price), 2)
        quantity = random.randint(1, 10)
        total_amount = round(unit_price * quantity, 2)
        
        region = random.choice(regions)
        payment = random.choice(payment_methods)
        
        record = [
            f"ORD-{10000+i}",
            date_str,
            category,
            product_name,
            material,
            quantity,
            unit_price,
            total_amount,
            region,
            payment
        ]
        data.append(record)
        
    # Sort by date
    data.sort(key=lambda x: x[1])
    
    output_file = 'historical_sales_data.csv'
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['OrderID', 'Date', 'Category', 'Product', 'Material', 'Quantity', 'UnitPrice', 'TotalAmount', 'Region', 'PaymentMethod'])
        writer.writerows(data)
        
    print(f"Successfully generated {output_file} with {num_records} records.")

if __name__ == "__main__":
    generate_data(5000)


