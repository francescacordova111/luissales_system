from db import cursor
import pandas as pd

# export csv
def export_csv():

    cursor.execute("""
    SELECT * FROM sales
    """)

    data = cursor.fetchall()

    df = pd.DataFrame(data, columns=[
        "ID",
        "Product",
        "Category",
        "Quantity",
        "Price",
        "Total",
        "Date"
    ])

    df.to_csv("sales_report.csv", index=False)


# export excel
def export_excel():

    cursor.execute("""
    SELECT * FROM sales
    """)

    data = cursor.fetchall()

    df = pd.DataFrame(data, columns=[
        "ID",
        "Product",
        "Category",
        "Quantity",
        "Price",
        "Total",
        "Date"
    ])

    df.to_excel("sales_report.xlsx", index=False)