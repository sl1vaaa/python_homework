import sqlite3
import pandas as pd


conn = None

try:
    conn = sqlite3.connect("C:/Users/miros/CTD-repos/python_class/python_homework/db/lesson.db")

    query = """
        SELECT
            line_items.line_item_id,
            line_items.quantity,
            products.product_id,
            products.product_name,
            products.price
        FROM line_items
        JOIN products
        ON line_items.product_id = products.product_id
    """

    df = pd.read_sql_query(query, conn)

    print("\n--- Original DataFrame ---")
    print(df.head())

    df['total'] = df['quantity'] * df['price']

    print("\n--- DataFrame with Total ---")
    print(df.head())

    summary = df.groupby('product_id').agg({
        'line_item_id': 'count',
        'total': 'sum',
        'product_name': 'first'
    })

    print("\n--- Grouped DataFrame ---")
    print(summary.head())

    summary = summary.sort_values(by='product_name')

    print("\n--- Sorted Summary ---")
    print(summary.head())

    summary.to_csv("order_summary.csv")

    print("\nData successfully exported to order_summary.csv!")

except sqlite3.Error as error:
    print(f"SQLite error: {error}")

except Exception as error:
    print(f"Error: {error}")

finally:
    if conn:
        conn.close()
        print("Database connection closed.")
