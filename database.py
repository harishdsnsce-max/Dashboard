import psycopg2
import pandas as pd
import numpy as np
import os

# ---- Connection settings ----
# Best practice: use environment variables instead of hardcoding credentials.
DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": os.getenv("DB_PORT", "5432"),
    "dbname": os.getenv("DB_NAME", "sales_db"),
    "user": os.getenv("DB_USER", "postgres"),
    "password": os.getenv("DB_PASSWORD", "root"),
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def create_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id SERIAL PRIMARY KEY,
            month TEXT,
            region TEXT,
            product TEXT,
            sales_rep TEXT,
            revenue INTEGER,
            units_sold INTEGER,
            target INTEGER
        )
    ''')
    conn.commit()

    # Only seed data if the table is empty
    cursor.execute("SELECT COUNT(*) FROM sales")
    count = cursor.fetchone()[0]

    if count == 0:
        np.random.seed(42)

        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                  'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        regions = ['North', 'South', 'East', 'West']
        products = ['Product A', 'Product B', 'Product C']
        reps = ['Arun', 'Priya', 'Karthik', 'Meena', 'Raj']

        records = []
        for month in months:
            for region in regions:
                for product in products:
                    records.append((
                        month,
                        region,
                        product,
                        np.random.choice(reps),
                        int(np.random.randint(50000, 200000)),
                        int(np.random.randint(50, 300)),
                        int(np.random.randint(80000, 180000)),
                    ))

        cursor.executemany('''
            INSERT INTO sales (month, region, product, sales_rep, revenue, units_sold, target)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        ''', records)

        conn.commit()
        print("✅ sales table created and seeded successfully!")
    else:
        print("ℹ️ sales table already has data, skipping seed.")

    cursor.close()
    conn.close()


def get_sales_data():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM sales", conn)
    conn.close()
    return df


def add_record(month, region, product, sales_rep, revenue, units_sold, target):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO sales (month, region, product, sales_rep, revenue, units_sold, target)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    ''', (month, region, product, sales_rep, revenue, units_sold, target))
    conn.commit()
    cursor.close()
    conn.close()


def delete_record(record_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM sales WHERE id = %s", (record_id,))
    conn.commit()
    cursor.close()
    conn.close()


if __name__ == "__main__":
    create_database()