import sqlite3

# 1. Создаем и подключаемся к базе данных (файл delivery_simple.db)
connection = sqlite3.connect('delivery_simple.db')
cursor = connection.cursor()

# 2. СОЗДАЕМ ТАБЛИЦЫ (Сущности, Атрибуты, Первичные (PK) и Внешние ключи (FK))

# Таблица категорий меню
cursor.execute('''
CREATE TABLE IF NOT EXISTS categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT NOT NULL
)''')

# Таблица блюд (Связь 1:M с категориями через category_id)
cursor.execute('''
CREATE TABLE IF NOT EXISTS dishes (
    dish_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price INTEGER NOT NULL,
    category_id INTEGER,
    FOREIGN KEY (category_id) REFERENCES categories (category_id)
)''')

# Таблица клиентов
cursor.execute('''
CREATE TABLE IF NOT EXISTS customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    phone TEXT NOT NULL
)''')

# Таблица заказов (Связь 1:M с клиентами через customer_id)
cursor.execute('''
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    status TEXT NOT NULL,
    customer_id INTEGER,
    FOREIGN KEY (customer_id) REFERENCES customers (customer_id)
)''')

# Промежуточная таблица для связи МНОГИЕ КО МНОГИМ (Заказы <-> Блюда)
cursor.execute('''
CREATE TABLE IF NOT EXISTS order_items (
    order_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER,
    dish_id INTEGER,
    quantity INTEGER NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders (order_id),
    FOREIGN KEY (dish_id) REFERENCES dishes (dish_id)
)''')


# 3. ЗАПОЛНЯЕМ ТЕСТОВЫМИ ДАННЫМИ (Эмуляция бизнес-процесса)

# Добавляем категорию и блюдо
cursor.execute("INSERT INTO categories (category_name) VALUES ('Пицца')")
cursor.execute("INSERT INTO dishes (name, price, category_id) VALUES ('Пепперони', 590, 1)")

# Добавляем клиента
cursor.execute("INSERT INTO customers (full_name, phone) VALUES ('Иван Иванов', '+79991112233')")

# Создаем заказ для этого клиента (customer_id = 1)
cursor.execute("INSERT INTO orders (status, customer_id) VALUES ('Готовится', 1)")

# Добавляем в этот заказ (order_id = 1) блюдо Пепперони (dish_id = 1) в количестве 2 шт.
cursor.execute("INSERT INTO order_items (order_id, dish_id, quantity) VALUES (1, 1, 2)")


# Сохраняем изменения и закрываем базу
connection.commit()
connection.close()

print(" ТАБЛИЦЫ СОЗДАНЫ И ЗАПОЛНЕНЫ! ВСЁ РАБОТАЕТ БЕЗ ЛИШНИХ БИБЛИОТЕК!")
