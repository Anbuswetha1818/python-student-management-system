import sqlite3
 
def connect_db():
    conn = sqlite3.connect("student.sqlite")
    cursor = conn.cursor()
 
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL
        )
    """)
 
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            username TEXT,
            student_id TEXT,
            age INTEGER,
            mobile TEXT,
            gender TEXT,
            departments TEXT,
            course TEXT,
            address TEXT,
            FOREIGN KEY(username) REFERENCES users(username)
        )
    """)
 
    conn.commit()
    conn.close()
 
def register_user(username, password):
    try:
        conn = sqlite3.connect("student.sqlite")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()
 
def validate_user(username, password):
    conn = sqlite3.connect("student.sqlite")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    result = cursor.fetchone()
    conn.close()
    return result
 
def save_student_data(username, student_id, age, mobile, gender, departments, course, address):
    conn = sqlite3.connect("student.sqlite")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (username, student_id, age, mobile, gender, departments, course, address) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (username, student_id, age, mobile, gender, departments, course, address)
    )
    conn.commit()
    conn.close()