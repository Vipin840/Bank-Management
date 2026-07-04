from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vipin@55",
    database="bankdb"
)

cursor = db.cursor()

# ---------------- HOME ----------------
@app.route("/")
def home():
    return render_template("index.html")

# ---------------- CREATE ACCOUNT ----------------
@app.route("/create_account", methods=["POST"])
def create_account():

    account_no = request.form["account_no"]
    name = request.form["name"]
    balance = request.form["balance"]
    pin = request.form["pin"]

    cursor.execute("""
        INSERT INTO accounts(account_no,name,balance,pin)
        VALUES(%s,%s,%s,%s)
    """, (account_no, name, balance, pin))

    db.commit()
    return "✅ Account Created Successfully"

# ---------------- DEPOSIT ----------------
@app.route("/deposit", methods=["POST"])
def deposit():

    account_no = request.form["account_no"]
    amount = float(request.form["amount"])

    cursor.execute("""
        UPDATE accounts
        SET balance = balance + %s
        WHERE account_no=%s
    """, (amount, account_no))

    db.commit()
    return "💰 Deposit Successful"

# ---------------- WITHDRAW ----------------
@app.route("/withdraw", methods=["POST"])
def withdraw():

    account_no = request.form["account_no"]
    amount = float(request.form["amount"])

    cursor.execute("SELECT balance FROM accounts WHERE account_no=%s", (account_no,))
    data = cursor.fetchone()

    if not data:
        return "❌ Account Not Found"

    if amount > float(data[0]):
        return "❌ Insufficient Balance"

    cursor.execute("""
        UPDATE accounts
        SET balance = balance - %s
        WHERE account_no=%s
    """, (amount, account_no))

    db.commit()
    return "🏧 Withdrawal Successful"

# ---------------- BALANCE CHECK ----------------
@app.route("/balance", methods=["POST"])
def balance():

    account_no = request.form["account_no"]
    pin = request.form["pin"]

    cursor.execute("""
        SELECT balance FROM accounts
        WHERE account_no=%s AND pin=%s
    """, (account_no, pin))

    data = cursor.fetchone()

    if data:
        return f"💰 Balance: ₹{data[0]}"

    return "❌ Invalid Account No or PIN"

# ---------------- CHANGE PIN ----------------
@app.route("/change_pin", methods=["POST"])
def change_pin():

    account_no = request.form["account_no"]
    old_pin = request.form["old_pin"]
    new_pin = request.form["new_pin"]

    cursor.execute("""
        SELECT pin FROM accounts
        WHERE account_no=%s
    """, (account_no,))

    data = cursor.fetchone()

    if not data:
        return "❌ Account Not Found"

    if data[0] != old_pin:
        return "❌ Old PIN Incorrect"

    cursor.execute("""
        UPDATE accounts
        SET pin=%s
        WHERE account_no=%s
    """, (new_pin, account_no))

    db.commit()
    return "🔐 PIN Changed Successfully"

# ---------------- DELETE ACCOUNT ----------------
@app.route("/delete_account", methods=["POST"])
def delete_account():

    account_no = request.form["account_no"]

    cursor.execute("DELETE FROM accounts WHERE account_no=%s", (account_no,))
    db.commit()

    return "🗑 Account Deleted Successfully"

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)