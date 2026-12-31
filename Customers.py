from Database import conn

class Customers:
    def _init_(self):
        pass

    @staticmethod
    def create_table():
        cur = conn.cursor()
        cur.execute(
            """CREATE TABLE IF NOT EXISTS customers(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(100) NOT NULL,
            contact VARCHAR(15) NOT NULL
            )"""
        )
        conn.commit()
        cur.close()

    @staticmethod
    def insert_customer(name, contact):
        cur = conn.cursor()
        cur.execute(
            """INSERT INTO customers (name, contact)
            VALUES (?, ?)""",
            (name, contact),
        )
        conn.commit()
        cur.close()

    @staticmethod
    def update_customer(customer_id, name=None, contact=None):
        cur = conn.cursor()
        cur.execute("SELECT * FROM customers WHERE id = ?", (customer_id,))
        customer = cur.fetchone()
        if not customer:
            print(">>>>>customer not found")
            cur.close()
            return
        update_fields = []
        values = []
        if name:
            update_fields.append("name = ?")
            values.append(name)
        if contact:
            update_fields.append("contact = ?")
            values.append(contact)
        if update_fields:
            values.append(customer_id)
            update_query = f"UPDATE customers SET {', '.join(update_fields)} WHERE id = ?"
            cur.execute(update_query, tuple(values))
            conn.commit()
        cur.close()

    @staticmethod
    def delete_customer(customer_id):
        cur = conn.cursor()
        cur.execute(
            "DELETE FROM customers WHERE id = ?",
            (customer_id,),
        )
        conn.commit()
        cur.close()

    @staticmethod
    def get_all_customers():
        cur = conn.cursor()
        cur.execute("SELECT * FROM customers")
        customers = cur.fetchall()
        cur.close()
        return customers

    @staticmethod
    def customer_menu():
        while True:
            print("1. Create table")
            print("2. Insert customer")
            print("3. Update customer")
            print("4. Delete customer")
            print("5. View customer")
            print("0. Exit customer")
            choice = input("Enter choice: ")
            if choice == "1":
                Customers.create_table()
                print(">>>>>Customer table created")
            elif choice == "2":
                name = input("Enter customer name: ")
                contact = input("Enter customer contact: ")
                Customers.insert_customer(name, contact)
                print(">>>>>Customer inserted")
            elif choice == "3":
                customer_id = input("Enter customer id: ")
                name = input("Enter customer name: ")
                contact = input("Enter customer contact: ")
                Customers.update_customer(customer_id, name, contact)
                print(">>>>>Customer updated")
            elif choice == "4":
                customer_id = input("Enter customer id: ")
                Customers.delete_customer(customer_id)
                print(">>>>>Customer deleted")
            elif choice == "5":
                customers = Customers.get_all_customers()
                print(customers)
                print(">>>>>Customer fetched")
            elif choice == "0":
                print("Exiting..")
                break
            else:
                print("Invalid choice. please try again")

# Customers.customer_menu()
