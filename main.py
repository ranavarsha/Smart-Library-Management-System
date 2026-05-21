from tkinter import *
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime, timedelta

# ==========================================
# Smart Library Management System
# Developed By : Varsha Rana
# ==========================================

# ---------------- DATABASE ----------------

conn = sqlite3.connect("database.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_name TEXT,
    author_name TEXT,
    quantity INTEGER,
    status TEXT
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS issued_books(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT,
    book_name TEXT,
    issue_date TEXT,
    return_date TEXT,
    fine INTEGER
)
""")

conn.commit()

# ---------------- MAIN WINDOW ----------------

root = Tk()
root.title("Smart Library Management System")
root.state("zoomed")
root.config(bg="#eef2f7")

# ---------------- FUNCTIONS ----------------

# Add book into database
def add_book():

    book = book_entry.get()
    author = author_entry.get()
    quantity = quantity_entry.get()

    if book == "" or author == "" or quantity == "":
        messagebox.showerror("Error", "Please fill all details")
        return

    cur.execute("""
    INSERT INTO books(book_name, author_name, quantity, status)
    VALUES(?,?,?,?)
    """, (book, author, quantity, "Available"))

    conn.commit()

    messagebox.showinfo("Success", "Book added successfully")

    clear_fields()
    display_books()


# Show all books
def display_books():

    library_table.delete(*library_table.get_children())

    cur.execute("SELECT * FROM books")
    rows = cur.fetchall()

    for row in rows:
        library_table.insert("", END, values=row)


# Clear entry fields
def clear_fields():

    book_entry.delete(0, END)
    author_entry.delete(0, END)
    quantity_entry.delete(0, END)


# Search book
def search_book():

    search = search_entry.get()

    library_table.delete(*library_table.get_children())

    cur.execute("""
    SELECT * FROM books
    WHERE book_name LIKE ?
    """, ('%' + search + '%',))

    rows = cur.fetchall()

    for row in rows:
        library_table.insert("", END, values=row)


# Issue book
def issue_book():

    student = student_entry.get()
    book = issue_entry.get()

    if student == "" or book == "":
        messagebox.showerror("Error", "All fields required")
        return

    issue_date = datetime.now()
    return_date = issue_date + timedelta(days=15)

    cur.execute("""
    INSERT INTO issued_books(student_name, book_name, issue_date, return_date, fine)
    VALUES(?,?,?,?,?)
    """, (
        student,
        book,
        issue_date.strftime("%d-%m-%Y"),
        return_date.strftime("%d-%m-%Y"),
        0
    ))

    cur.execute("""
    UPDATE books
    SET status='Issued'
    WHERE book_name=?
    """, (book,))

    conn.commit()

    messagebox.showinfo("Success", "Book issued successfully")

    display_books()


# Return book
def return_book():

    book = issue_entry.get()

    if book == "":
        messagebox.showerror("Error", "Enter book name")
        return

    current_date = datetime.now()

    cur.execute("""
    SELECT return_date FROM issued_books
    WHERE book_name=?
    """, (book,))

    data = cur.fetchone()

    if data:

        return_date = datetime.strptime(data[0], "%d-%m-%Y")

        days_late = (current_date - return_date).days

        fine = 0

        if days_late > 0:
            fine = days_late * 10

        cur.execute("""
        UPDATE books
        SET status='Available'
        WHERE book_name=?
        """, (book,))

        conn.commit()

        messagebox.showinfo(
            "Book Returned",
            f"Book returned successfully\nFine: ₹{fine}"
        )

        display_books()

    else:
        messagebox.showerror("Error", "Book record not found")


# ---------------- TITLE ----------------

title = Label(
    root,
    text="SMART LIBRARY MANAGEMENT SYSTEM",
    font=("Arial", 24, "bold"),
    bg="#eef2f7",
    fg="#1f3c88"
)

title.pack(pady=15)

# ---------------- LEFT FRAME ----------------

left_frame = Frame(root, bg="white", bd=2, relief=RIDGE)
left_frame.place(x=20, y=80, width=350, height=700)

Label(
    left_frame,
    text="Manage Books",
    font=("Arial", 18, "bold"),
    bg="white"
).pack(pady=15)

Label(left_frame, text="Book Name", bg="white").pack()

book_entry = Entry(left_frame, width=30, font=("Arial", 11))
book_entry.pack(pady=5)

Label(left_frame, text="Author Name", bg="white").pack()

author_entry = Entry(left_frame, width=30, font=("Arial", 11))
author_entry.pack(pady=5)

Label(left_frame, text="Quantity", bg="white").pack()

quantity_entry = Entry(left_frame, width=30, font=("Arial", 11))
quantity_entry.pack(pady=5)

Button(
    left_frame,
    text="Add Book",
    width=20,
    bg="#1f77b4",
    fg="white",
    command=add_book
).pack(pady=10)

Button(
    left_frame,
    text="Clear",
    width=20,
    bg="gray",
    fg="white",
    command=clear_fields
).pack(pady=5)

# ---------------- SEARCH ----------------

Label(
    left_frame,
    text="Search Book",
    font=("Arial", 14, "bold"),
    bg="white"
).pack(pady=15)

search_entry = Entry(left_frame, width=30)
search_entry.pack(pady=5)

Button(
    left_frame,
    text="Search",
    width=20,
    bg="#28a745",
    fg="white",
    command=search_book
).pack(pady=10)

# ---------------- ISSUE FRAME ----------------

Label(
    left_frame,
    text="Issue / Return Book",
    font=("Arial", 14, "bold"),
    bg="white"
).pack(pady=8)

student_entry = Entry(left_frame, width=30)
student_entry.pack(pady=10)
student_entry.insert(0, "Student Name")

issue_entry = Entry(left_frame, width=30)
issue_entry.pack(pady=5)
issue_entry.insert(0, "Book Name")

Button(
    left_frame,
    text="Issue Book",
    width=18,
    bg="#ff9800",
    fg="white",
    command=issue_book
).pack(pady=5)

Button(
    left_frame,
    text="Return Book",
    width=20,
    bg="#dc3545",
    fg="white",
    command=return_book
).pack(pady=5)

# ---------------- TABLE FRAME ----------------

table_frame = Frame(root, bg="white", bd=2, relief=RIDGE)
table_frame.place(x=390, y=80, width=920, height=700)

scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
scroll_y = Scrollbar(table_frame, orient=VERTICAL)

library_table = ttk.Treeview(
    table_frame,
    columns=("ID", "Book", "Author", "Qty", "Status"),
    xscrollcommand=scroll_x.set,
    yscrollcommand=scroll_y.set
)

scroll_x.pack(side=BOTTOM, fill=X)
scroll_y.pack(side=RIGHT, fill=Y)

scroll_x.config(command=library_table.xview)
scroll_y.config(command=library_table.yview)

library_table.heading("ID", text="ID")
library_table.heading("Book", text="Book Name")
library_table.heading("Author", text="Author")
library_table.heading("Qty", text="Quantity")
library_table.heading("Status", text="Status")

library_table["show"] = "headings"

library_table.column("ID", width=50)
library_table.column("Book", width=200)
library_table.column("Author", width=180)
library_table.column("Qty", width=100)
library_table.column("Status", width=120)

library_table.pack(fill=BOTH, expand=1)

display_books()

root.mainloop()