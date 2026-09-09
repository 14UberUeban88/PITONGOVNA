import sqlite3

# 1. Создаем базу данных прямо в памяти (или пишем имя файла 'college.db')
connection = sqlite3.connect(":memory:")
cursor = connection.cursor()

# 2. Создаем таблицу по вашим указаниям
cursor.execute("""
CREATE TABLE Students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    birth_date DATE,
    email TEXT UNIQUE NOT NULL,
    course_name TEXT NOT NULL,
    enrollment_date DATE
);
""")

# 3. Заполняем её тестовыми данными (Иван и Анна на Python, Петр и Алексей на Web)
students_data = [
    (1, 'Иван Иванов', '2004-05-15', 'ivan@mail.com', 'Python', '2026-09-01'),
    (2, 'Петр Петров', '2003-11-20', 'petr@mail.com', 'Web', '2026-09-01'),
    (3, 'Анна Сидорова', '2005-02-10', 'anna@mail.com', 'Python', '2026-09-02'),
    (4, 'Елена Новикова', '2004-08-30', 'elena@mail.com', 'Data Science', '2026-09-03'),
    (5, 'Алексей Кузнецов', '2003-04-25', 'alex@mail.com', 'Web', '2026-09-03')
]

cursor.executemany("""
INSERT INTO Students (id, name, birth_date, email, course_name, enrollment_date)
VALUES (?, ?, ?, ?, ?, ?);
""", students_data)
connection.commit()

# 4. Выполняем тот самый запрос с GROUP BY и HAVING
cursor.execute("""
SELECT course_name, COUNT(id) 
FROM Students
GROUP BY course_name
HAVING COUNT(id) > 1;
""")

# 5. Выводим результат в консоль VS Code
rows = cursor.fetchall()
print("Курсы, на которые записалось более 1 студента:")

for row in rows:
    print(f"Курс: {row[0]:<15} | Количество студентов: {row[1]}")


# Закрываем базу данных
connection.close()
