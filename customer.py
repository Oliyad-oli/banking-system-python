from database import connect_db

def authenticate():
    acc = int(input("Account Number: "))
    pin = input("PIN: ")

    conn = connect_db()
    cur = conn.cursor()

    cur.execute("SELECT * FROM customers WHERE account_no=? AND pin=?", (acc, pin))
    user = cur.fetchone()
    conn.close()

    return user

def deposit(acc):
    amount = float(input("Amount to deposit: "))
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("UPDATE customers SET balance = balance + ? WHERE account_no=?", (amount, acc))
    cur.execute("INSERT INTO transactions (account_no, type, amount) VALUES (?, 'Deposit', ?)", (acc, amount))

    conn.commit()
    conn.close()
    print("✅ Deposit successful")

def withdraw(acc):
    amount = float(input("Amount to withdraw: "))
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("SELECT balance FROM customers WHERE account_no=?", (acc,))
    balance = cur.fetchone()[0]

    if amount > balance:
        print("❌ Insufficient balance")
        return

    cur.execute("UPDATE customers SET balance = balance - ? WHERE account_no=?", (amount, acc))
    cur.execute("INSERT INTO transactions (account_no, type, amount) VALUES (?, 'Withdraw', ?)", (acc, amount))

    conn.commit()
    conn.close()
    print("✅ Withdrawal successful")

def transfer(acc):
    target = int(input("Target Account: "))
    amount = float(input("Amount: "))

    conn = connect_db()
    cur = conn.cursor()

    cur.execute("SELECT balance FROM customers WHERE account_no=?", (acc,))
    balance = cur.fetchone()[0]

    if amount > balance:
        print("❌ Insufficient balance")
        return

    cur.execute("UPDATE customers SET balance = balance - ? WHERE account_no=?", (amount, acc))
    cur.execute("UPDATE customers SET balance = balance + ? WHERE account_no=?", (amount, target))

    cur.execute("INSERT INTO transactions VALUES (NULL, ?, 'Transfer Out', ?, CURRENT_TIMESTAMP)", (acc, amount))
    cur.execute("INSERT INTO transactions VALUES (NULL, ?, 'Transfer In', ?, CURRENT_TIMESTAMP)", (target, amount))

    conn.commit()
    conn.close()
    print("✅ Transfer successful")

def view_transactions(acc):
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("""
    SELECT type, amount, timestamp FROM transactions WHERE account_no=?
    """, (acc,))

    rows = cur.fetchall()
    print("\n📜 TRANSACTION HISTORY")
    for r in rows:
        print(f"{r[2]} | {r[0]} | {r[1]}")

    conn.close()
