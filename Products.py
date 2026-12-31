# Product CRUD operations (create table, insert, update, delete, view).
from Database import conn

class Products:
    def _init_(self, name, description, price, quantity):
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity

    def create_table():
        cur = conn.cursor()
        cur.execute('''CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(100) NOT NULL,
            description TEXT,
            price DECIMAL(10, 2) NOT NULL,
            quantity INTEGER NOT NULL
        )''')
        conn.commit()
        cur.close()

    def insert_product(name, description, price, quantity):
        cur = conn.cursor()
        cur.execute('''INSERT INTO products (name, description, price, quantity)
            VALUES (?, ?, ?, ?)''',
            (name, description, price, quantity))
        conn.commit()
        cur.close()

    def update_product(product_id, name=None, description=None, price=None, quantity=None):
        cur = conn.cursor()
        cur.execute('SELECT * FROM products WHERE id = ?', (product_id,))
        product = cur.fetchone()
        if not product:
            print("Product not found")
            cur.close()
            return
        update_fields = []
        values = []
        if name:
            update_fields.append("name = ?")
            values.append(name)
        if description:
            update_fields.append("description = ?")
            values.append(description)
        if price:
            update_fields.append("price = ?")
            values.append(price)
        if quantity:
            update_fields.append("quantity = ?")
            values.append(quantity)
        if update_fields:
            values.append(product_id)
            update_query = f"UPDATE products SET {', '.join(update_fields)} WHERE id = ?"
            cur.execute(update_query, tuple(values))
            conn.commit()
        cur.close()

    def delete_product(product_id):
        cur = conn.cursor()
        cur.execute('DELETE FROM products WHERE id = ?', (product_id,))
        conn.commit()
        cur.close()

    def view_products():
        cur = conn.cursor()
        cur.execute('SELECT * FROM products')
        products = cur.fetchall()
        cur.close()
        return products

    def view_product_id(product_id):
        cur = conn.cursor()
        cur.execute('SELECT * FROM products WHERE id = ?', (product_id,))
        product = cur.fetchone()
        cur.close()
        return product

# Menu
def product_menu():
    while True:
        print("1. Create Table")
        print("2. Insert Product")
        print("3. Update Product")
        print("4. Delete Product")
        print("5. View Products")
        print("6. View Product by ID")
        print("0. Exit")

        choice = input("Enter choice: ")
        if choice == '1':
            Products.create_table()
            print("Table created")

        elif choice == '2':
            name = input("Enter product name: ")
            description = input("Enter product description: ")
            price = float(input("Enter product price: "))
            quantity = int(input("Enter product quantity: "))
            Products.insert_product(name, description, price, quantity)
            print("Product inserted")

        elif choice == '3':
            product_id = int(input("Enter product id: "))
            name = input("Enter product name: ")
            description = input("Enter product description: ")
            price = float(input("Enter product price: "))
            quantity = int(input("Enter product quantity: "))
            Products.update_product(product_id, name, description, price, quantity)
            print("Product updated")

        elif choice == '4':
            product_id = int(input("Enter product id: "))
            Products.delete_product(product_id)
            print("Product deleted")

        elif choice == '5':
            products = Products.view_products()
            for product in products:
                print(product)
            print("Product viewed")

        elif choice == '6':
            product_id = int(input("Enter product id: "))
            product = Products.view_product_id(product_id)
            print(product)
            print("Product viewed")

        elif choice == '0':
            print("Exiting...")
            break
