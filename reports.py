from tkinter import *
from tkinter import ttk
import sqlite3
from datetime import datetime

# ==========================================
# Reports Module
# ==========================================

# Database Connection
conn = sqlite3.connect("database.db")
cur = conn.cursor()

# Main Window
root = Tk()

root.title("Library Reports")

root.state("zoomed")

root.config(bg="#eef2f7")

# ---------------- FUNCTIONS ----------------

# Show all books
def show_books():

    report_table.delete(*report_table.get_children())

    cur.execute("""
    SELECT * FROM books
    """)

    rows = cur.fetchall()

    for row in rows:
        report_table.insert("", END, values=row)


# Show issued books
def show_issued_books():

    report_table.delete(*report_table.get_children())

    cur.execute("""
    SELECT * FROM issued_books
    """)

    rows = cur.fetchall()

    for row in rows:
        report_table.insert("", END, values=row)


# Show overdue books
def show_overdue_books():

    report_table.delete(*report_table.get_children())

    current_date = datetime.now()

    cur.execute("""
    SELECT * FROM issued_books
    """)

    rows = cur.fetchall()

    for row in rows:

        return_date = datetime.strptime(row[4], "%d-%m-%Y")

        if current_date > return_date:

            report_table.insert("", END, values=row)


# ---------------- TITLE ----------------

Label(
    root,
    text="LIBRARY REPORTS MODULE",
    font=("Arial", 28, "bold"),
    bg="#eef2f7",
    fg="#1f3c88"
).pack(pady=20)

# ---------------- BUTTON FRAME ----------------

button_frame = Frame(root, bg="white", bd=2, relief=RIDGE)
button_frame.place(x=20, y=100, width=300, height=250)

Button(
    button_frame,
    text="Master List of Books",
    width=25,
    height=2,
    bg="#1f77b4",
    fg="white",
    command=show_books
).pack(pady=15)

Button(
    button_frame,
    text="Active Issued Books",
    width=25,
    height=2,
    bg="#28a745",
    fg="white",
    command=show_issued_books
).pack(pady=15)

Button(
    button_frame,
    text="Overdue Returns",
    width=25,
    height=2,
    bg="#dc3545",
    fg="white",
    command=show_overdue_books
).pack(pady=15)

# ---------------- TABLE FRAME ----------------

table_frame = Frame(root, bg="white", bd=2, relief=RIDGE)
table_frame.place(x=350, y=100, width=1100, height=600)

scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
scroll_y = Scrollbar(table_frame, orient=VERTICAL)

report_table = ttk.Treeview(
    table_frame,
    columns=(
        "ID",
        "Column1",
        "Column2",
        "Column3",
        "Column4",
        "Column5"
    ),
    xscrollcommand=scroll_x.set,
    yscrollcommand=scroll_y.set
)

scroll_x.pack(side=BOTTOM, fill=X)
scroll_y.pack(side=RIGHT, fill=Y)

scroll_x.config(command=report_table.xview)
scroll_y.config(command=report_table.yview)

report_table.heading("ID", text="ID")
report_table.heading("Column1", text="Data 1")
report_table.heading("Column2", text="Data 2")
report_table.heading("Column3", text="Data 3")
report_table.heading("Column4", text="Data 4")
report_table.heading("Column5", text="Data 5")

report_table["show"] = "headings"

report_table.column("ID", width=80)
report_table.column("Column1", width=180)
report_table.column("Column2", width=180)
report_table.column("Column3", width=180)
report_table.column("Column4", width=180)
report_table.column("Column5", width=180)

report_table.pack(fill=BOTH, expand=1)

root.mainloop()