import sqlite3

def init_db():
    # 1. Connect to the database (it will create attendance.db if it doesn't exist)
    conn = sqlite3.connect('attendance.db')
    cursor = conn.cursor()

    # 2. Create the 'logs' table with the correct columns
    # We use 'IF NOT EXISTS' so it doesn't crash if the table is already there
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            time TEXT NOT NULL
        )
    ''')

    # 3. Save and Close
    conn.commit()
    conn.close()
    print("✅ Database and 'logs' table are ready!")

if __name__ == "__main__":
    init_db()