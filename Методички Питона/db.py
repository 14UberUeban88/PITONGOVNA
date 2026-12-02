import sqlite3

conn = sqlite3.connect('compa.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department_id INTEGER)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS departments (
    department_id INTEGER PRIMARY KEY,
    department_name TEXT NOT NULL)
''')

cursor.execute("""INSERT INTO employees (id, name, department_id) VALUES
    (1, 'Alice', 1),
    (2, 'Bob', 2),
    (3, 'Charlie', 3)""")

cursor.execute("""INSERT INTO departments (department_id, department_name) VALUES 
    (1, 'HR'),
    (2, 'IT'),
    (4, 'Sales')""")

conn.commit()

print()
cursor.execute('''SELECT employees.name, departments.department_name
FROM employees
INNER JOIN departments ON employees.department_id = departments.department_id''')
for row in cursor.fetchall():
    print(f"{row[0]} - {row[1]}")

print()
cursor.execute('''
SELECT employees.name, departments.department_name
FROM employees
LEFT JOIN departments ON employees.department_id = departments.department_id
''')
for row in cursor.fetchall():
    print(f"{row[0]} - {row[1]}")

conn.close()