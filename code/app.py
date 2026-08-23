import os
from flask import Flask, request
import sqlite3

app = Flask(__name__)

# Vulnerability 1: SQL Injection
@app.route("/user")
def get_user():
    user_id = request.args.get("id")
    conn = sqlite3.connect("db.sqlite")
    cursor = conn.cursor()
    # Direct string concatenation leads to SQLi
    query = f"SELECT * FROM users WHERE id = '{user_id}'"
    cursor.execute(query)
    return str(cursor.fetchall())

# Vulnerability 2: Command Injection
@app.route("/ping")
def ping():
    host = request.args.get("host")
    # Executing raw user input directly in shell
    os.system(f"ping -c 1 {host}")
    return "Ping executed"
