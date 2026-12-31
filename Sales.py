from Database import conn

class Sales:
    def _init_(self):
        pass

    @staticmethod
    def create_table():
        cur = conn.cursor()
        cur.execute(
            """CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            date DATE NOT NULL,
            total_amount DECIMAL(10,2) NOT NULL,
            CONSTRAINT fk_sales_customer
            FOREIGN KEY (customer_id)
            REFERENCES customers(id)
            ON DELETE CASCADE
            )"""
        )
        conn.commit()
        cur.close()

    @staticmethod
    def insert_sale(customer_id, date, total_amount):
        cur = conn.cursor()
        cur.execute(
            """INSERT INTO sales(customer_id, date, total_amount)
            VALUES (?, ?, ?)""",
            (customer_id, date, total_amount),
        )
        conn.commit()
        cur.close()

    @staticmethod
    def update_sale(sale_id, customer_id=None, date=None, total_amount=None):
        cur = conn.cursor()
        cur.execute("SELECT * FROM sales WHERE id = ?", (sale_id,))
        sale = cur.fetchone()
        if not sale:
            print(">>>>>sale not found")
            cur.close()
            return
        update_fields = []
        values = []
        if customer_id:
            update_fields.append("customer_id = ?")
            values.append(customer_id)
        if date:
            update_fields.append("date = ?")
            values.append(date)
        if total_amount:
            update_fields.append("total_amount = ?")
            values.append(total_amount)
        if update_fields:
            values.append(sale_id)
            update_query = f"UPDATE sales SET {', '.join(update_fields)} WHERE id = ?"
            cur.execute(update_query, tuple(values))
            print(">>>>>sale Updated")
            conn.commit()
        cur.close()

    @staticmethod
    def delete_sale(sale_id):
        cur = conn.cursor()
        cur.execute(
            "DELETE FROM sales WHERE id = ?",
            (sale_id,),
        )
        conn.commit()
        cur.close()

    @staticmethod
    def view_sales():
        cur = conn.cursor()
        cur.execute("SELECT * FROM sales")
        sales = cur.fetchall()
        cur.close()
        return sales

    @staticmethod
    def view_sale_id(sale_id):
        cur = conn.cursor()
        cur.execute("SELECT * FROM sales WHERE id = ?", (sale_id,))
        sales = cur.fetchall()
        cur.close()
        return sales

    @staticmethod
    def generate_bill(sale_id):
        cur = conn.cursor()
        cur.execute("SELECT * FROM sale_items WHERE sale_id = ?", (sale_id,))
        sale_items = cur.fetchall()
        total_amount = 0
        for item in sale_items:
            total_amount += item[4] * item[3]
        cur.close()
        return total_amount

    # Analytical Queries
    @staticmethod
    def total_sale_by_date(start_date, end_date):
        cur = conn.cursor()
        cur.execute(
            "SELECT SUM(total_amount) FROM sales WHERE date BETWEEN ? AND ?",
            (start_date, end_date),
        )
        total_sales = cur.fetchone()
        cur.close()
        return total_sales

    @staticmethod
    def get_top_selling_products():
        cur = conn.cursor()
        cur.execute(
            """SELECT product_id, SUM(quantity) AS total_quantity
            FROM sale_items
            GROUP BY product_id
            ORDER BY total_quantity DESC
            LIMIT 5"""
        )
        total_products = cur.fetchall()
        cur.close()
        return total_products

    @staticmethod
    def get_sale_by_customer(customer_id):
        cur = conn.cursor()
        cur.execute("SELECT * FROM sales WHERE customer_id = ?", (customer_id,))
        sales = cur.fetchall()
        cur.close()
        return sales

    @staticmethod
    def sale_menu():
        while True:
            print("1. Create table")
            print("2. Insert sale")
            print("3. Update sale")
            print("4. Delete sale")
            print("5. View sales")
            print("6. View sale By ID")
            print("7. Generate Bill")
            print("8. total sale by date")
            print("9. Top 5 selling products")
            print("10. Sales By Customers")
            print("0. Exit Sales")
            choice = input("Enter choice: ")
            if choice == "1":
                Sales.create_table()
                print(">>>>>sale table created")
            elif choice == "2":
                customer_id = input("Enter Customer ID: ")
                date = input("Enter Sales Date: ")
                total_amount = input("Enter Sale Amount: ")
                Sales.insert_sale(customer_id, date, total_amount)
                print(">>>>>sale inserted")
            elif choice == "3":
                sale_id = input("Enter Sale ID: ")
                customer_id = input("Enter Customer ID: ")
                date = input("Enter Sales Date: ")
                total_amount = input("Enter Sale Amount: ")
                Sales.update_sale(sale_id, customer_id, date, total_amount)
                print(">>>>>sale updated")
            elif choice == "4":
                sale_id = input("Enter sale id: ")
                Sales.delete_sale(sale_id)
                print(">>>>>sale deleted")
            elif choice == "5":
                sales = Sales.view_sales()
                print(sales)
                print(">>>>>sale fetched")
            elif choice == "6":
                sale_id = input("Enter sale id: ")
                sale = Sales.view_sale_id(sale_id)
                print(sale)
                print(">>>>>sale fetched")
            elif choice == "7":
                sale_id = input("Enter sale id: ")
                bill = Sales.generate_bill(sale_id)
                print(bill)
                print(">>>>>sale fetched")
            elif choice == "8":
                start_date = input("Enter Start Date: ")
                end_date = input("Enter End Date: ")
                sale = Sales.total_sale_by_date(start_date, end_date)
                print(sale)
                print(">>>>>sale fetched")
            elif choice == "9":
                products = Sales.get_top_selling_products()
                print(products)
                print(">>>>>products fetched")
            elif choice == "10":
                customer_id = input("Enter Customer ID: ")
                sales = Sales.get_sale_by_customer(customer_id)
                print(sales)
                print(">>>>>sales fetched")
            elif choice == "0":
                print("Exiting..")
                break
            else:
                print("Invalid choice. please try again")

# Sales.sale_menu()
