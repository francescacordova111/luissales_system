from db import cursor

# view all sales
def get_sales():

    cursor.execute("""
    SELECT * FROM sales
    """)

    return cursor.fetchall()


# search product
def search_sale(keyword):

    cursor.execute("""
    SELECT * FROM sales
    WHERE product_name LIKE ?
    """, ('%' + keyword + '%',))

    return cursor.fetchall()