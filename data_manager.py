import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, 'sales.db')
CSV_FILE = os.path.join(BASE_DIR, 'sales_data.csv')

def initialize_database():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            category TEXT,
            product TEXT,
            quantity INTEGER,
            price REAL,
            total REAL
        )
    ''')
    
    cursor.execute('SELECT COUNT(*) FROM sales')
    count = cursor.fetchone()[0]
    
    if count == 0 and os.path.exists(CSV_FILE):
        df = pd.read_csv(CSV_FILE)
        df.to_sql('sales', conn, if_exists='append', index=False)
        
    conn.commit()
    conn.close()

def get_all_data(category_filter=None):
    conn = sqlite3.connect(DB_FILE)
    if category_filter and category_filter != "All":
        query = "SELECT * FROM sales WHERE category = ?"
        df = pd.read_sql_query(query, conn, params=(category_filter,))
    else:
        query = "SELECT * FROM sales"
        df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def get_categories():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('SELECT DISTINCT category FROM sales')
    categories = [row[0] for row in cursor.fetchall()]
    conn.close()
    return ["All"] + categories

def add_sale(date, category, product, quantity, price):
    total = quantity * price
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO sales (date, category, product, quantity, price, total)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (date, category, product, quantity, price, total))
    conn.commit()
    conn.close()
    
def update_sale(sale_id, date, category, product, quantity, price):
    total = quantity * price
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE sales
        SET date=?, category=?, product=?, quantity=?, price=?, total=?
        WHERE id=?
    ''', (date, category, product, quantity, price, total, sale_id))
    conn.commit()
    conn.close()
    
def delete_sale(sale_id):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM sales WHERE id=?', (sale_id,))
    conn.commit()
    conn.close()
