from db import cursor, conn

# delete sale
def delete_sale(id):

    cursor.execute("""
    DELETE FROM sales
    WHERE id = ?
    """, (id,))

    conn.commit()