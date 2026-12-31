from Database import conn

def insert_sample_data():
    cur = conn.cursor()

    # Check if products already exist so data doesn't duplicate on refresh
    cur.execute("SELECT COUNT(*) FROM products")
    if cur.fetchone()[0] > 0:
        cur.close()
        return

    # 1. Sample Customers
    customers = [
        ("Aarav Sharma", "9876543210"),
        ("Priya Patel", "9823456781"),
        ("Rohan Verma", "9812345672"),
        ("Sneha Gupta", "9765432103"),
        ("Vikram Singh", "9898765434"),
        ("Ananya Joshi", "9871234565"),
        ("Karan Malhotra", "9820123456"),
        ("Neha Reddy", "9845012347"),
        ("Amit Kumar", "9910023458"),
        ("Pooja Mehta", "9825098769"),
    ]
    cur.executemany(
        "INSERT INTO customers (name, contact) VALUES (?, ?)",
        customers
    )

    # 2. Sample Products
    products = [
        ("Wireless Mouse", "2.4GHz Ergonomic Mouse", 599.00, 45),
        ("Mechanical Keyboard", "RGB Blue Switch Keyboard", 2499.00, 20),
        ("USB-C Hub", "7-in-1 Type-C Adapter", 1299.00, 30),
        ("Laptop Stand", "Adjustable Aluminum Stand", 899.00, 25),
        ("HDMI Cable", "2m 4K Braided Cable", 349.00, 60),
        ("Webcam 1080p", "HD USB Webcam with Mic", 1499.00, 15),
        ("Gaming Headset", "Over-ear Surround Sound", 1999.00, 18),
        ("External SSD 1TB", "Portable NVMe SSD", 6499.00, 10),
        ("Bluetooth Speaker", "10W Portable Speaker", 1199.00, 22),
        ("Monitor Light Bar", "LED Desk Lamp for Monitor", 1699.00, 12),
    ]
    cur.executemany(
        "INSERT INTO products (name, description, price, quantity) VALUES (?, ?, ?, ?)",
        products
    )

    # 3. Sample Sales
    sales = [
        (1, "2026-12-01", 3098.00),
        (2, "2026-12-03", 1299.00),
        (3, "2026-12-05", 2398.00),
        (4, "2026-12-08", 6499.00),
        (5, "2026-12-10", 1999.00),
        (6, "2026-12-12", 1848.00),
        (7, "2026-12-15", 1699.00),
        (8, "2026-12-18", 2998.00),
    ]
    cur.executemany(
        "INSERT INTO sales (customer_id, date, total_amount) VALUES (?, ?, ?)",
        sales
    )

    # 4. Sample Sale Items
    sale_items = [
        (1, 1, 1, 599.00),
        (1, 2, 1, 2499.00),
        (2, 3, 1, 1299.00),
        (3, 9, 2, 1199.00),
        (4, 8, 1, 6499.00),
        (5, 7, 1, 1999.00),
        (6, 6, 1, 1499.00),
        (6, 5, 1, 349.00),
        (7, 10, 1, 1699.00),
        (8, 6, 2, 1499.00),
    ]
    cur.executemany(
        "INSERT INTO sale_items (sale_id, product_id, quantity, price) VALUES (?, ?, ?, ?)",
        sale_items
    )

    conn.commit()
    cur.close()
