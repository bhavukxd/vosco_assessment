from src.db import get_connection
from src.embeddings import get_embedding

conn = get_connection()
cur = conn.cursor()

# ---- Product name embeddings ----
cur.execute("SELECT id, name FROM products WHERE name_embedding IS NULL")
products = cur.fetchall()

for pid, name in products:
    embedding = get_embedding(name)
    cur.execute(
        "UPDATE products SET name_embedding = %s WHERE id = %s",
        (embedding, pid)
    )

# ---- Customer name embeddings ----
cur.execute("SELECT id, customer_name FROM orders WHERE customer_embedding IS NULL")
orders = cur.fetchall()

for oid, cname in orders:
    embedding = get_embedding(cname)
    cur.execute(
        "UPDATE orders SET customer_embedding = %s WHERE id = %s",
        (embedding, oid)
    )

conn.commit()
cur.close()
conn.close()

print("Embeddings generated and stored")
