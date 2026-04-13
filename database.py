import sqlite3

def init_db():
   
    conn = sqlite3.connect('attendance.db')
    cursor = conn.cursor()


    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            time TEXT NOT NULL
        )
    ''')

    conn.commit()
    conn.close()
    print("✅ Database and 'logs' table are ready!")

if __name__ == "__main__":
    init_db()
