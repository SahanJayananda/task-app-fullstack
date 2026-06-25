import sqlite3

conn = sqlite3.connect('tasks.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY,
        text TEXT,
        done INTEGER
    )
''')

cursor.execute('''INSERT INTO tasks (text, done) VALUES ('Buy milk', 0)''')
conn.commit()

cursor.execute('SELECT * FROM tasks')
rows = cursor.fetchall()
print(rows)

conn.close()