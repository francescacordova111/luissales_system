import tkinter as tk
from tkinter import ttk, messagebox

from PIL import Image, ImageTk

from db import setup_database

from create import add_sale
from read import *
from update import update_sale
from delete import delete_sale

from report import *
from export import *

# setup database
setup_database()

# main window
root = tk.Tk()

root.title("Luis Bakery Sales System")

root.geometry("1100x700")

root.config(bg="white")

# ======================
# LOGO
# ======================

img = Image.open("bakery_logo.png")

img = img.resize((120, 120))

photo = ImageTk.PhotoImage(img)

logo = tk.Label(
    root,
    image=photo,
    bg="white"
)

logo.pack(pady=5)

# ======================
# TITLE
# ======================

title = tk.Label(
    root,
    text="LUIS BAKERY SALES SYSTEM",
    font=("Arial", 22, "bold"),
    bg="white",
    fg="red"
)

title.pack(pady=10)

# ======================
# FORM
# ======================

form_frame = tk.Frame(root, bg="white")

form_frame.pack(pady=10)

# product
tk.Label(
    form_frame,
    text="Product Name",
    bg="white",
    fg="red"
).grid(row=0, column=0)

product_entry = tk.Entry(form_frame)
product_entry.grid(row=0, column=1)

# category
tk.Label(
    form_frame,
    text="Category",
    bg="white",
    fg="red"
).grid(row=1, column=0)

category_entry = tk.Entry(form_frame)
category_entry.grid(row=1, column=1)

# quantity
tk.Label(
    form_frame,
    text="Quantity",
    bg="white",
    fg="red"
).grid(row=2, column=0)

quantity_entry = tk.Entry(form_frame)
quantity_entry.grid(row=2, column=1)

# price
tk.Label(
    form_frame,
    text="Price",
    bg="white",
    fg="red"
).grid(row=0, column=2)

price_entry = tk.Entry(form_frame)
price_entry.grid(row=0, column=3)

# date
tk.Label(
    form_frame,
    text="Date",
    bg="white",
    fg="red"
).grid(row=1, column=2)

date_entry = tk.Entry(form_frame)
date_entry.grid(row=1, column=3)

# ======================
# TABLE
# ======================

tree = ttk.Treeview(root)

tree["columns"] = (
    "ID",
    "Product",
    "Category",
    "Quantity",
    "Price",
    "Total",
    "Date"
)

tree.column("#0", width=0)

for col in tree["columns"]:

    tree.column(col, anchor=tk.CENTER, width=120)

    tree.heading(col, text=col)

tree.pack(pady=20)

# ======================
# FUNCTIONS
# ======================

# refresh table
def refresh_table():

    for item in tree.get_children():
        tree.delete(item)

    for row in get_sales():
        tree.insert("", tk.END, values=row)

# add data
def add_data():

    try:

        add_sale(
            product_entry.get(),
            category_entry.get(),
            int(quantity_entry.get()),
            float(price_entry.get()),
            date_entry.get()
        )

        messagebox.showinfo(
            "Success",
            "Record Added"
        )

        refresh_table()

    except:

        messagebox.showerror(
            "Error",
            "Invalid Input"
        )

# delete data
def delete_data():

    selected = tree.focus()

    values = tree.item(selected, "values")

    delete_sale(values[0])

    refresh_table()

# search
def search_data():

    keyword = product_entry.get()

    data = search_sale(keyword)

    for item in tree.get_children():
        tree.delete(item)

    for row in data:
        tree.insert("", tk.END, values=row)

# reports
def overall_report():

    messagebox.showinfo(
        "Overall Sales",
        f"Overall Sales: PHP {total_sales()}"
    )

def daily_report():

    messagebox.showinfo(
        "Daily Sales",
        f"Daily Sales: PHP {daily_sales()}"
    )

def monthly_report():

    messagebox.showinfo(
        "Monthly Sales",
        f"Monthly Sales: PHP {monthly_sales()}"
    )

def yearly_report():

    messagebox.showinfo(
        "Yearly Sales",
        f"Yearly Sales: PHP {yearly_sales()}"
    )

# ======================
# BUTTONS
# ======================

button_frame = tk.Frame(root, bg="white")

button_frame.pack(pady=15)

# add
tk.Button(
    button_frame,
    text="ADD",
    command=add_data,
    bg="red",
    fg="white",
    width=12
).grid(row=0, column=0, padx=5)

# delete
tk.Button(
    button_frame,
    text="DELETE",
    command=delete_data,
    bg="red",
    fg="white",
    width=12
).grid(row=0, column=1, padx=5)

# search
tk.Button(
    button_frame,
    text="SEARCH",
    command=search_data,
    bg="red",
    fg="white",
    width=12
).grid(row=0, column=2, padx=5)

# overall
tk.Button(
    button_frame,
    text="OVERALL",
    command=overall_report,
    bg="red",
    fg="white",
    width=12
).grid(row=0, column=3, padx=5)

# daily
tk.Button(
    button_frame,
    text="DAILY",
    command=daily_report,
    bg="red",
    fg="white",
    width=12
).grid(row=1, column=0, padx=5, pady=5)

# monthly
tk.Button(
    button_frame,
    text="MONTHLY",
    command=monthly_report,
    bg="red",
    fg="white",
    width=12
).grid(row=1, column=1, padx=5, pady=5)

# yearly
tk.Button(
    button_frame,
    text="YEARLY",
    command=yearly_report,
    bg="red",
    fg="white",
    width=12
).grid(row=1, column=2, padx=5, pady=5)

# chart
tk.Button(
    button_frame,
    text="CHART",
    command=sales_chart,
    bg="red",
    fg="white",
    width=12
).grid(row=1, column=3, padx=5, pady=5)

# csv
tk.Button(
    button_frame,
    text="CSV",
    command=export_csv,
    bg="red",
    fg="white",
    width=12
).grid(row=2, column=0, padx=5, pady=5)

# excel
tk.Button(
    button_frame,
    text="EXCEL",
    command=export_excel,
    bg="red",
    fg="white",
    width=12
).grid(row=2, column=1, padx=5, pady=5)

# load records
refresh_table()

# run system
root.mainloop()
