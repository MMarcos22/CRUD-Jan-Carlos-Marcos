
import sqlite3

DB_NAME = 'alumnos.db'

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS alumno (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                apellido TEXT NOT NULL,
                edad INTEGER NOT NULL
            )
        ''')
        conn.commit()

def get_all_alumnos():
    with get_connection() as conn:
        return conn.execute('SELECT * FROM alumno').fetchall()

def get_alumno(id):
    with get_connection() as conn:
        return conn.execute('SELECT * FROM alumno WHERE id = ?', (id,)).fetchone()

def add_alumno(nombre, apellido, edad):
    with get_connection() as conn:
        conn.execute('INSERT INTO alumno (nombre, apellido, edad) VALUES (?, ?, ?)', (nombre, apellido, edad))
        conn.commit()

def update_alumno(id, nombre, apellido, edad):
    with get_connection() as conn:
        conn.execute('UPDATE alumno SET nombre = ?, apellido = ?, edad = ? WHERE id = ?', (nombre, apellido, edad, id))
        conn.commit()

def delete_alumno(id):
    with get_connection() as conn:
        conn.execute('DELETE FROM alumno WHERE id = ?', (id,))
        conn.commit()
