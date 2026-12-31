import Database 
from Customers import Customers
from Products import Products
from Sales import Sales



def main_menu():
    while True:
        print("1. Customer Management")
        print("2. Product Management")
        print("3. Sales Management")
        print("4. Exit Application")
        Choice = input("Select an option: ")
        if Choice == "1":
            Customers.customer_menu()
        elif Choice == "2":
            Products.product_menu()
        elif Choice == "3":
            Sales.sale_menu()
        elif Choice == "4":
            print("Existing Application..")
            break 
        else:
            print("Invalid choice. Please try again")
            

if __name__ == "__main__":
    main_menu()