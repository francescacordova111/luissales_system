from db import cursor, conn

# add sales
def add_sale(product, category, quantity, price, date):

    total = quantity * price

    cursor.execute("""
    INSERT INTO sales
    (product_name, category, quantity, price, total, date)

    VALUES (?, ?, ?, ?, ?, ?)
    """,
    (product, category, quantity, price, total, date))

    conn.commit()
