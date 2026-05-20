from db import cursor, conn

# update sale
def update_sale(id, product, category, quantity, price, date):

    total = quantity * price

    cursor.execute("""
    UPDATE sales

    SET
        product_name = ?,
        category = ?,
        quantity = ?,
        price = ?,
        total = ?,
        date = ?

    WHERE id = ?
    """,

    (product, category, quantity, price, total, date, id))

    conn.commit()