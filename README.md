# Student Database

A Python and SQLite demo for storing student records, course registrations, and grades. The script loads sample data for three students, prints the database tables, and runs SQL queries to report each student's highest grade and the average grade for a selected student.

## Run locally

Install Python 3 and run these commands in a terminal. The script uses Python's built-in `sqlite3` module.

```bash
git clone https://github.com/MarcAnthonyBouMikhael/Student-Database.git
cd Student-Database
python3 Student-Database.py
```

On Windows, you can use `py -3 Student-Database.py` for the last command.

The script creates `students.db` in the current directory. **Every run clears the three demo tables and reloads the sample data.**

## Database schema

| Table | Contents | Primary key |
| --- | --- | --- |
| `student` | Student ID, name, and age | `student_id` |
| `registered_courses` | Student and course IDs for each registration | `(student_id, course_id)` |
| `grades` | Numeric grade for each student and course pair | `(student_id, course_id)` |

SQLite enforces the foreign keys from `registered_courses` and `grades` to `student`.

## Grade queries

- **Highest grade per student** uses `MAX` and `GROUP BY`, then joins the result back to `grades` to retrieve the corresponding course ID. Tied grades return all matching courses.
- **Average grade for one student** uses a parameterized `AVG` query. To change the selected student, edit `student_to_check` near the end of [the script](Student-Database.py).

## Example output

```text
Max grade per student (student_id, course_id, grade):
(1, 102, 95.0)
(2, 101, 91.0)
(3, 104, 90.0)

Average grade for student 1:
(1, 87.0)
```
