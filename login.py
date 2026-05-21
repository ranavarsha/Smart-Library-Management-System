from tkinter import *
from tkinter import messagebox
import sqlite3
import os

# Database connection
conn = sqlite3.connect("database.db")
cur = conn.cursor()

# Create user table
cur.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT,
    role TEXT
)
""")

# Default admin user
cur.execute("""
INSERT OR IGNORE INTO users(username,password,role)
VALUES('admin','admin123','Admin')
""")

conn.commit()

# Login function
def login():

    username = username_entry.get()
    password = password_entry.get()

    cur.execute("""
    SELECT * FROM users
    WHERE username=? AND password=?
    """, (username, password))

    user = cur.fetchone()

    if user:

        role = user[3]

        messagebox.showinfo(
            "Login Success",
            f"Welcome {role}"
        )

        root.destroy()

        os.system("python dashboard.py")

    else:
        messagebox.showerror(
            "Error",
            "Invalid Username or Password"
        )

# Main window
root = Tk()

root.title("Library Login")
root.geometry("400x300")
root.config(bg="#eef2f7")

Label(
    root,
    text="Library Login System",
    font=("Arial", 18, "bold"),
    bg="#eef2f7",
    fg="#1f3c88"
).pack(pady=20)

Label(root, text="Username", bg="#eef2f7").pack()

username_entry = Entry(root, width=30)
username_entry.pack(pady=5)

Label(root, text="Password", bg="#eef2f7").pack()

password_entry = Entry(root, width=30, show="*")
password_entry.pack(pady=5)

Button(
    root,
    text="Login",
    width=20,
    bg="#1f77b4",
    fg="white",
    command=login
).pack(pady=20)

Button(
    root,
    text="Cancel",
    width=20,
    bg="gray",
    fg="white",
    command=root.destroy
).pack()

root.mainloop()