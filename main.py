from database import create_tables
from admin import create_account, view_customers
from customer import authenticate, deposit, withdraw, transfer, view_transactions

def admin_menu():
    while True:
        print("""
        === BANK ADMIN MENU ===
        1. Create Account
        2. View Customers
        3. Exit
        """)
        ch = input("Choose: ")

        if ch == "1":
            create_account()
        elif ch == "2":
            view_customers()
        elif ch == "3":
            break

def customer_menu(acc):
    while True:
        print("""
        === CUSTOMER MENU ===
        1. Deposit
        2. Withdraw
        3. Transfer
        4. Transaction History
        5. Logout
        """)
        ch = input("Choose: ")

        if ch == "1":
            deposit(acc)
        elif ch == "2":
            withdraw(acc)
        elif ch == "3":
            transfer(acc)
        elif ch == "4":
            view_transactions(acc)
        elif ch == "5":
            break

def main():
    create_tables()

    while True:
        print("""
        ===== BANK MANAGEMENT SYSTEM =====
        1. Admin Login
        2. Customer Login
        3. Exit
        """)
        choice = input("Select: ")

        if choice == "1":
            admin_menu()
        elif choice == "2":
            user = authenticate()
            if user:
                customer_menu(user[0])
            else:
                print("❌ Invalid login")
        elif choice == "3":
            break

main()
