import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.db import get_connection

conn = get_connection()
cur = conn.cursor()

cur.execute("""
INSERT INTO departments (name) VALUES
('HR'), ('Engineering'), ('Sales')
""")

cur.execute("""
INSERT INTO employees (name, department_id, email, salary) VALUES
('Alice', 2, 'alice@company.com', 70000),
('Bob', 1, 'bob@company.com', 50000),
('Charlie', 3, 'charlie@company.com', 60000)
""")

cur.execute("""
INSERT INTO products (name, price) VALUES
('Laptop', 80000),
('Mouse', 1200),
('Keyboard', 2500)
""")

cur.execute("""
INSERT INTO orders (customer_name, employee_id, order_total, order_date) VALUES
('John Doe', 1, 82500, '2025-01-01'),
('Jane Smith', 3, 2500, '2025-01-05')
""")

conn.commit()
cur.close()
conn.close()

print("Sample data inserted")
