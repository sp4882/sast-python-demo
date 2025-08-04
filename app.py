from flask import Flask, request
import os
import sqlite3

app = Flask(__name__)

# Vulnerability 1: Command Injection
@app.route('/ping')
def ping():
    host = request.args.get('host')
    os.system("ping " + host)  # 🔴 Dangerous!

# Vulnerability 2: SQL Injection
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)  # 🔴 Vulnerable!
    result = cursor.fetchone()
    return "Login Successful" if result else "Login Failed"

if __name__ == "__main__":
    app.run(debug=True)
