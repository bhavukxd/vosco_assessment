def run_salary_query(conn, department, min_salary):
    sql = """
        SELECT e.name, e.salary
        FROM employees e
        JOIN departments d ON e.department_id = d.id
        WHERE d.name = %s AND e.salary > %s;
    """

    cur = conn.cursor()
    cur.execute(sql, (department, min_salary))
    results = cur.fetchall()

    return results, sql   # ✅ TWO VALUES
