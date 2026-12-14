import sqlite3

conn = None

try:
    conn = sqlite3.connect("../db/lesson.db")
    conn.execute("PRAGMA foreign_keys = 1")

    #Task 1

    query = """
        SELECT
            orders.order_id,
            SUM(products.price * line_items.quantity) AS total_price
        FROM orders
        JOIN line_items
            ON orders.order_id = line_items.order_id
        JOIN products
            ON line_items.product_id = products.product_id
        GROUP BY orders.order_id
        ORDER BY orders.order_id
        LIMIT 5;
    """

    cursor = conn.cursor()
    cursor.execute(query)

    results = cursor.fetchall()

    print("First 5 Orders and Their Total Prices:")

    for row in results:
        print(f"Order ID: {row[0]}, Total Price: ${row[1]:.2f}")

    #Task 2

    query2 = """
        SELECT
            customers.customer_name,
            AVG(order_totals.total_price) AS average_total_price
        FROM customers
        LEFT JOIN (
            SELECT
                orders.customer_id AS customer_id_b,
                SUM(products.price * line_items.quantity) AS total_price
            FROM orders
            JOIN line_items
                ON orders.order_id = line_items.order_id
            JOIN products
                ON line_items.product_id = products.product_id
            GROUP BY orders.order_id, orders.customer_id
        ) AS order_totals
            ON customers.customer_id = order_totals.customer_id_b
        GROUP BY customers.customer_id, customers.customer_name;
    """

    cursor.execute(query2)

    results2 = cursor.fetchall()

    print("\nAverage Order Price for Each Customer:")

    for row in results2:
        if row[1] is not None:
            print(f"Customer: {row[0]}, Average Order Price: ${row[1]:.2f}")
        else:
            print(f"Customer: {row[0]}, Average Order Price: No orders")

    #Task 3

    conn.execute("BEGIN")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT customer_id
        FROM customers
        WHERE customer_name = ?
    """, ("Perez and Sons",))

    customer = cursor.fetchone()

    if customer is None:
        raise ValueError("Customer Perez and Sons was not found.")

    customer_id = customer[0]

    cursor.execute("""
        SELECT employee_id
        FROM employees
        WHERE first_name = ?
        AND last_name = ?
    """, ("Miranda", "Harris"))

    employee = cursor.fetchone()

    if employee is None:
        raise ValueError("Employee Miranda Harris was not found.")

    employee_id = employee[0]

    cursor.execute("""
        SELECT product_id, product_name, price
        FROM products
        ORDER BY price ASC, product_id ASC
        LIMIT 5
    """)

    products = cursor.fetchall()

    if len(products) != 5:
        raise ValueError("Could not find five products.")

    cursor.execute("""
        INSERT INTO orders (customer_id, employee_id, date)
        VALUES (?, ?, date('now'))
    """, (customer_id, employee_id))

    order_id = cursor.lastrowid

    for product in products:
        product_id = product[0]

        cursor.execute("""
            INSERT INTO line_items (order_id, product_id, quantity)
            VALUES (?, ?, ?)
        """, (order_id, product_id, 10))

    conn.commit()

    print("\nNew order successfully created!")
    print("Order ID:", order_id)

    cursor.execute("""
        SELECT
            line_items.line_item_id,
            line_items.quantity,
            products.product_name
        FROM line_items
        JOIN products
            ON line_items.product_id = products.product_id
        WHERE line_items.order_id = ?
    """, (order_id,))

    results3 = cursor.fetchall()

    print("\nNew Order Details:")
    for row in results3:
        print(
            f"Line Item ID: {row[0]}, "
            f"Quantity: {row[1]}, "
            f"Product: {row[2]}"
        )

    #Task 4

    query4 = """
    SELECT
        employees.employee_id,
        employees.first_name,
        employees.last_name,
        COUNT(orders.order_id) AS order_count
    FROM employees
    JOIN orders
        ON employees.employee_id = orders.employee_id
    GROUP BY
        employees.employee_id,
        employees.first_name,
        employees.last_name
    HAVING COUNT(orders.order_id) > 5
    ORDER BY order_count DESC;
    """

    cursor.execute(query4)
    results4 = cursor.fetchall()

    print("\nTASK 4: Employees with More Than 5 Orders")

    for row in results4:
        print(
            f"Employee ID: {row[0]}, "
            f"First Name: {row[1]}, "
            f"Last Name: {row[2]}, "
            f"Order Count: {row[3]}"
        )

except sqlite3.Error as error:
    print(f"SQLite error: {error}")

finally:
    if conn:
        conn.close()
        print("Database connection closed.")