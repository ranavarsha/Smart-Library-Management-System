from tkinter import *
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime, timedelta

# ==========================================
# Membership Management Module
# ==========================================

# Database Connection
conn = sqlite3.connect("database.db")
cur = conn.cursor()

# Create Membership Table
cur.execute("""
CREATE TABLE IF NOT EXISTS memberships(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    first_name TEXT,
    last_name TEXT,
    contact_number TEXT,
    address TEXT,
    aadhaar TEXT,
    start_date TEXT,
    end_date TEXT
)
""")

conn.commit()

# ---------------- FUNCTIONS ----------------

# Add membership
def add_membership():

    first = first_name_entry.get()
    last = last_name_entry.get()
    contact = contact_entry.get()
    address = address_entry.get()
    aadhaar = aadhaar_entry.get()

    if first == "" or last == "" or contact == "" or address == "" or aadhaar == "":
        messagebox.showerror("Error", "All fields are mandatory")
        return

    start_date = datetime.now()
    end_date = start_date + timedelta(days=180)

    cur.execute("""
    INSERT INTO memberships(
    first_name,
    last_name,
    contact_number,
    address,
    aadhaar,
    start_date,
    end_date
    )
    VALUES(?,?,?,?,?,?,?)
    """, (
        first,
        last,
        contact,
        address,
        aadhaar,
        start_date.strftime("%d-%m-%Y"),
        end_date.strftime("%d-%m-%Y")
    ))

    conn.commit()

    messagebox.showinfo(
        "Success",
        "Membership Added Successfully"
    )

    clear_fields()
    display_memberships()


# Display memberships
def display_memberships():

    membership_table.delete(*membership_table.get_children())

    cur.execute("SELECT * FROM memberships")

    rows = cur.fetchall()

    for row in rows:
        membership_table.insert("", END, values=row)


# Clear fields
def clear_fields():

    first_name_entry.delete(0, END)
    last_name_entry.delete(0, END)
    contact_entry.delete(0, END)
    address_entry.delete(0, END)
    aadhaar_entry.delete(0, END)


# Select record from table
def get_data(event):

    selected = membership_table.focus()

    data = membership_table.item(selected)

    row = data["values"]

    if row:

        first_name_entry.delete(0, END)
        last_name_entry.delete(0, END)
        contact_entry.delete(0, END)
        address_entry.delete(0, END)
        aadhaar_entry.delete(0, END)

        first_name_entry.insert(0, row[1])
        last_name_entry.insert(0, row[2])
        contact_entry.insert(0, row[3])
        address_entry.insert(0, row[4])
        aadhaar_entry.insert(0, row[5])


# Update membership
def update_membership():

    selected = membership_table.focus()

    data = membership_table.item(selected)

    row = data["values"]

    if not row:
        messagebox.showerror("Error", "Please select a record")
        return

    member_id = row[0]

    cur.execute("""
    UPDATE memberships
    SET first_name=?,
        last_name=?,
        contact_number=?,
        address=?,
        aadhaar=?
    WHERE id=?
    """, (
        first_name_entry.get(),
        last_name_entry.get(),
        contact_entry.get(),
        address_entry.get(),
        aadhaar_entry.get(),
        member_id
    ))

    conn.commit()

    messagebox.showinfo(
        "Updated",
        "Membership Updated Successfully"
    )

    display_memberships()
    clear_fields()

# ---------------- MAIN WINDOW ----------------

root = Tk()

root.title("Membership Management")

root.state("zoomed")

root.config(bg="#eef2f7")

# Title
Label(
    root,
    text="Membership Management System",
    font=("Arial", 22, "bold"),
    bg="#eef2f7",
    fg="#1f3c88"
).pack(pady=15)

# Left Frame
left_frame = Frame(root, bg="white", bd=2, relief=RIDGE)
left_frame.place(x=30, y=100, width=380, height=550)

Label(left_frame, text="First Name", bg="white").pack(pady=5)

first_name_entry = Entry(left_frame, width=30)
first_name_entry.pack()

Label(left_frame, text="Last Name", bg="white").pack(pady=5)

last_name_entry = Entry(left_frame, width=30)
last_name_entry.pack()

Label(left_frame, text="Contact Number", bg="white").pack(pady=5)

contact_entry = Entry(left_frame, width=30)
contact_entry.pack()

Label(left_frame, text="Address", bg="white").pack(pady=5)

address_entry = Entry(left_frame, width=30)
address_entry.pack()

Label(left_frame, text="Aadhaar Number", bg="white").pack(pady=5)

aadhaar_entry = Entry(left_frame, width=30)
aadhaar_entry.pack()

Button(
    left_frame,
    text="Add Membership",
    width=20,
    bg="#1f77b4",
    fg="white",
    command=add_membership
).pack(pady=15)

Button(
    left_frame,
    text="Update Membership",
    width=20,
    bg="#28a745",
    fg="white",
    command=update_membership
).pack(pady=5)

Button(
    left_frame,
    text="Clear",
    width=20,
    bg="gray",
    fg="white",
    command=clear_fields
).pack(pady=5)

# Right Frame
right_frame = Frame(root, bg="white", bd=2, relief=RIDGE)
right_frame.place(x=450, y=100, width=1000, height=550)

scroll_y = Scrollbar(right_frame, orient=VERTICAL)
scroll_x = Scrollbar(right_frame, orient=HORIZONTAL)

membership_table = ttk.Treeview(
    right_frame,
    columns=(
        "ID",
        "First",
        "Last",
        "Contact",
        "Address",
        "Aadhaar",
        "Start",
        "End"
    ),
    xscrollcommand=scroll_x.set,
    yscrollcommand=scroll_y.set
)

scroll_y.pack(side=RIGHT, fill=Y)
scroll_x.pack(side=BOTTOM, fill=X)


scroll_y.config(command=membership_table.yview)
scroll_x.config(command=membership_table.xview)


membership_table.heading("ID", text="ID")
membership_table.heading("First", text="First Name")
membership_table.heading("Last", text="Last Name")
membership_table.heading("Contact", text="Contact")
membership_table.heading("Address", text="Address")
membership_table.heading("Aadhaar", text="Aadhaar")
membership_table.heading("Start", text="Start Date")
membership_table.heading("End", text="End Date")

membership_table["show"] = "headings"

membership_table.column("ID", width=40)
membership_table.column("First", width=100)
membership_table.column("Last", width=100)
membership_table.column("Contact", width=120)
membership_table.column("Address", width=150)
membership_table.column("Aadhaar", width=140)
membership_table.column("Start", width=100)
membership_table.column("End", width=100)

membership_table.pack(fill=BOTH, expand=1)

membership_table.bind("<ButtonRelease-1>", get_data)

display_memberships()

root.mainloop()