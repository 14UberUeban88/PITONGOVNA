import sqlite3

# 1. Создаем базу и таблицы
conn = sqlite3.connect('University.db')
cursor = conn.cursor()

cursor.execute("CREATE TABLE IF NOT EXISTS Students (StudentID INTEGER PRIMARY KEY AUTOINCREMENT, FirstName TEXT, LastName TEXT)")
cursor.execute("CREATE TABLE IF NOT EXISTS Courses (CourseID INTEGER PRIMARY KEY AUTOINCREMENT, CourseName TEXT, Credits INTEGER)")
cursor.execute("CREATE TABLE IF NOT EXISTS Enrollments (StudentID INTEGER, CourseID INTEGER)")

# 2. Добавляем данные
cursor.execute("INSERT INTO Students (FirstName, LastName) VALUES ('Иван', 'Иванов')")
cursor.execute("INSERT INTO Courses (CourseName, Credits) VALUES ('Python', 5)")
cursor.execute("INSERT INTO Enrollments (StudentID, CourseID) VALUES (1, 1)")
conn.commit()

# 3. Выполняем JOIN-запрос и выводим список на экран
query = """SELECT Students.FirstName, Students.LastName, Courses.CourseName 
           FROM Enrollments 
           JOIN Students ON Enrollments.StudentID = Students.StudentID 
           JOIN Courses ON Enrollments.CourseID = Courses.CourseID"""
cursor.execute(query)
print("Список студентов и курсов:", cursor.fetchall())

# 4. Очищаем таблицы (удаляем только данные)
cursor.execute("DELETE FROM Enrollments")
cursor.execute("DELETE FROM Students")
cursor.execute("DELETE FROM Courses")
conn.commit()

conn.close()
