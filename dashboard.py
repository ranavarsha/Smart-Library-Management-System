from tkinter import *
import os

# ==========================================
# Dashboard Module
# ==========================================

# Main Window
root = Tk()

root.title("Library Dashboard")

root.state("zoomed")

root.config(bg="#eef2f7")

# ---------------- FUNCTIONS ----------------

# Open Library Module
def open_library():

    os.system("python main.py")


# Open Membership Module
def open_membership():

    os.system("python membership.py")


# Open Reports Module
def open_reports():

    os.system("python reports.py")


# Logout
def logout():

    root.destroy()

    os.system("python login.py")


# ---------------- TITLE ----------------

Label(
    root,
    text="SMART LIBRARY MANAGEMENT DASHBOARD",
    font=("Arial", 30, "bold"),
    bg="#eef2f7",
    fg="#1f3c88"
).pack(pady=40)

# ---------------- BUTTON FRAME ----------------

button_frame = Frame(root, bg="white", bd=3, relief=RIDGE)
button_frame.place(x=450, y=180, width=500, height=400)

Button(
    button_frame,
    text="Library Management",
    font=("Arial", 16, "bold"),
    width=25,
    height=2,
    bg="#1f77b4",
    fg="white",
    command=open_library
).pack(pady=25)

Button(
    button_frame,
    text="Membership Management",
    font=("Arial", 16, "bold"),
    width=25,
    height=2,
    bg="#28a745",
    fg="white",
    command=open_membership
).pack(pady=25)

Button(
    button_frame,
    text="Reports Module",
    font=("Arial", 16, "bold"),
    width=25,
    height=2,
    bg="#ff9800",
    fg="white",
    command=open_reports
).pack(pady=25)

Button(
    button_frame,
    text="Logout",
    font=("Arial", 16, "bold"),
    width=25,
    height=2,
    bg="#dc3545",
    fg="white",
    command=logout
).pack(pady=25)

root.mainloop()