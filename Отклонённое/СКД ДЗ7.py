import sqlite3

# 1. Создаем базу и таблицу (все данные в одной таблице)
conn = sqlite3.connect('University_Single.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS Students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    birth_date TEXT,
    email TEXT UNIQUE,
    course_name TEXT,
    enrollment_date TEXT
)''')

# 2. Добавляем студентов на разные курсы
try:
    cursor.executemany('''INSERT INTO Students (name, birth_date, email, course_name, enrollment_date) 
                          VALUES (?, ?, ?, ?, ?)''', [
        ('Иван Иванов', '2004-05-12', 'ivan@mail.ru', 'Программирование', '2026-09-01'),
        ('Анна Петрова', '2005-02-20', 'anna@mail.ru', 'Высшая математика', '2026-09-01'),
        ('Сергей Сидоров', '2003-11-30', 'serg@mail.ru', 'Программирование', '2026-09-02')
    ])
    conn.commit()
except sqlite3.IntegrityError:
    pass  # Пропускаем ошибку дубликатов, если код запускается повторно

# 3. ВЛОЖЕННЫЙ ЗАПРОС для поиска студентов на курсе 'Программирование'
nested_query = '''
SELECT name, course_name 
FROM Students 
WHERE id IN (
    SELECT id 
    FROM Students 
    WHERE course_name = 'Программирование'
)'''

cursor.execute(nested_query)
print("Студенты курса программирования:", cursor.fetchall())

conn.close()
