import sqlite3

def create_db():
    conn = sqlite3.connect('hw.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_title TEXT NOT NULL CHECK(length(product_title) <= 200),
            price REAL NOT NULL DEFAULT 0.0,
            quantity INTEGER NOT NULL DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

def add_products():
    products = [
        ("Жидкое мыло", 120.50, 10),
        ("Мыло детское", 45.00, 20),
        ("Шампунь", 250.00, 5),
        ("Зубная паста", 95.00, 15),
        ("Стиральный порошок", 450.00, 3),
        ("Хлеб", 25.00, 50),
        ("Молоко", 75.00, 12),
        ("Шоколад", 80.00, 30),
        ("Чай", 150.00, 8),
        ("Кофе", 350.00, 4),
        ("Сахар", 65.00, 100),
        ("Мука", 55.00, 40),
        ("Масло", 180.00, 7),
        ("Соль", 15.00, 60),
        ("Салфетки", 35.00, 25)
    ]
    conn = sqlite3.connect('hw.db')
    cursor = conn.cursor()
    cursor.executemany('INSERT INTO products (product_title, price, quantity) VALUES (?, ?, ?)', products)
    conn.commit()
    conn.close()

def update_quantity(id, new_quantity):
    conn = sqlite3.connect('hw.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE products SET quantity = ? WHERE id = ?', (new_quantity, id))
    conn.commit()
    conn.close()

def update_price(id, new_price):
    conn = sqlite3.connect('hw.db')
    cursor = conn.cursor()
    cursor.execute('UPDATE products SET price = ? WHERE id = ?', (new_price, id))
    conn.commit()
    conn.close()

def delete_product(id):
    conn = sqlite3.connect('hw.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM products WHERE id = ?', (id,))
    conn.commit()
    conn.close()

def select_all_products():
    conn = sqlite3.connect('hw.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products')
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    conn.close()

def select_cheap_and_plenty():
    conn = sqlite3.connect('hw.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products WHERE price < 100 AND quantity > 5')
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    conn.close()

def search_by_title(title):
    conn = sqlite3.connect('hw.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM products WHERE product_title LIKE ?', ('%' + title + '%',))
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    conn.close()

# Тестирование всех функций
create_db()
add_products()
print("Все товары:")
select_all_products()

update_quantity(1, 100)
update_price(2, 50.00)
delete_product(3)

print("\nТовары дешевле 100 сом и больше 5 шт:")
select_cheap_and_plenty()

print("\nПоиск 'мыло':")
search_by_title("мыло")