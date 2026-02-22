import sqlite3

conn = sqlite3.connect('students.db')
conn.execute("PRAGMA foreign_keys = ON;")
cursor = conn.cursor()

def print_table(cursor, table_name):
    cursor.execute(f"SELECT * FROM {table_name}")
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]

    print(f"\nTable: {table_name}")
    print(" | ".join(columns))
    print("-" * 40)

    for row in rows:
        print(" | ".join(str(value) for value in row))

cursor.execute("""
CREATE TABLE IF NOT EXISTS student (
    student_id INT PRIMARY KEY,
    name TEXT NOT NULL,
    age INT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS registered_courses (
    student_id INT NOT NULL,
    course_id  INT NOT NULL,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS grades (
    student_id INT NOT NULL,
    course_id  INT NOT NULL,
    grade REAL NOT NULL,
    PRIMARY KEY (student_id, course_id),
    FOREIGN KEY (student_id) REFERENCES student(student_id)
)
""")

cursor.execute("DELETE FROM grades")
cursor.execute("DELETE FROM registered_courses")
cursor.execute("DELETE FROM student")
conn.commit()

students = [
    (1, 'Alice', 20),
    (2, 'Bob', 22),
    (3, 'Charlie', 21)
]
cursor.executemany("INSERT INTO student VALUES (?, ?, ?)", students)

registered = [
    (1, 101), (1, 102), (1, 103),
    (2, 101), (2, 104),
    (3, 102), (3, 104)
]
cursor.executemany("INSERT INTO registered_courses VALUES (?, ?)", registered)

grades_data = [
    (1, 101, 88),
    (1, 102, 95),
    (1, 103, 78),
    (2, 101, 91),
    (2, 104, 85),
    (3, 102, 67),
    (3, 104, 90)
]
cursor.executemany("INSERT INTO grades VALUES (?, ?, ?)", grades_data)

conn.commit()

print_table(cursor, "student")
print_table(cursor, "registered_courses")
print_table(cursor, "grades")

cursor.execute("""
SELECT g.student_id, g.course_id, g.grade
FROM grades g
JOIN (
    SELECT student_id, MAX(grade) AS max_grade
    FROM grades
    GROUP BY student_id
) m
ON g.student_id = m.student_id AND g.grade = m.max_grade
ORDER BY g.student_id;
""")

print("\nMax grade per student (student_id, course_id, grade):")
for row in cursor.fetchall():
    print(row)

student_to_check = 1
cursor.execute("""
SELECT student_id, AVG(grade) AS avg_grade
FROM grades
WHERE student_id = ?
GROUP BY student_id;
""", (student_to_check,))

print(f"\nAverage grade for student {student_to_check}:")
print(cursor.fetchone())

conn.close()