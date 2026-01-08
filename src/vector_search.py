from src.embeddings import get_embedding

def vector_customer_search(conn, text):
    emb = get_embedding(text)
    cur = conn.cursor()
    cur.execute(
        """
        SELECT customer_name, order_total
        FROM orders
        ORDER BY customer_embedding <-> %s::vector
        LIMIT 5
        """,
        (emb,)
    )
    return cur.fetchall()
