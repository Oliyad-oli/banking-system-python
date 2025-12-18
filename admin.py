from database import connect_db

def create_account():
    conn = connect_db()
    cur = conn.cursor()

    acc = int(input("Account Number: "))
    name = input("Customer Name: ")
    pin = input("Set 4-digit PIN: ")
    balance = float(input("Initial Deposit: "))

    cur.execute("""
    INSERT INTO customers VALUES (?, ?, ?, ?)
    """, (acc, name, pin, balance))

    conn.commit()
    conn.close()
    print("✅ Account created successfully")

def view_customers():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("SELECT account_no, name, balance FROM customers")
    rows = cur.fetchall()

    print("\n📋 CUSTOMER LIST")
    for r in rows:
        print(f"Acc: {r[0]} | Name: {r[1]} | Balance: {r[2]}")

    conn.close()
