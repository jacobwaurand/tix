import sqlite3

def get_db_connection():
    return sqlite3.connect('tix.db')

def get_db_cursor(con):
    return con.cursor()

def close_db_connection(con):
    con.close()

def initialize_db():
    con = get_db_connection()
    cur = get_db_cursor(con)

    try:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                status INTEGER NOT NULL DEFAULT 0,
                project_id INTEGER,
                FOREIGN KEY (project_id) REFERENCES projects(id)
            )
        """)
        con.commit()
    finally:
        close_db_connection(con)

def table_exists(table_name):
    con = get_db_connection()
    cur = get_db_cursor(con)
    try:
        cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (table_name,))
        result = cur.fetchone()
        return result is not None
    finally:
        close_db_connection(con)

def init_if_needed():
    if not table_exists('projects'):
        try:
            initialize_db()
        except Exception as e:
            print("Error initializing database:", e)

def create_project(name, description):
    con = get_db_connection()
    cur = get_db_cursor(con)
    try:
        cur.execute('INSERT INTO projects (name, description) VALUES (?, ?)', (name, description))
        con.commit()
        return cur.lastrowid
    finally:
        close_db_connection(con)

def get_projects():
    con = get_db_connection()
    cur = get_db_cursor(con)
    try:
        cur.execute('SELECT id, name, description FROM projects')
        return cur.fetchall()
    finally:
        close_db_connection(con)

def delete_project(project_id):
    con = get_db_connection()
    cur = get_db_cursor(con)
    try:
        cur.execute('DELETE FROM projects WHERE id = ?', (project_id,))
        con.commit()
    finally:
        close_db_connection(con)

def create_ticket(title, description, project_id):
    from models.ticket_statuses import TicketStatus
    con = get_db_connection()
    cur = get_db_cursor(con)
    try:
        cur.execute('INSERT INTO tickets (title, description, status, project_id) VALUES (?, ?, ?, ?)', 
                (title, description, TicketStatus.TO_DO.value, project_id))
        con.commit()
        return cur.lastrowid
    except Exception as e:
        raise ValueError("Invalid project Id or status") from e
    finally:
        close_db_connection(con)

def get_tickets_by_project(project_id):
    con = get_db_connection()
    cur = get_db_cursor(con)
    try:
        cur.execute('SELECT id, title, description, status FROM tickets WHERE project_id = ?', (project_id,))
        return cur.fetchall()
    finally:
        close_db_connection(con)

def update_ticket_status(ticket_id, new_status):
    con = get_db_connection()
    cur = get_db_cursor(con)
    try:
        cur.execute('UPDATE tickets SET status = ? WHERE id = ?', (new_status, ticket_id))
        con.commit()
    finally:
        close_db_connection(con)

def update_ticket_title(ticket_id, new_title):
    con = get_db_connection()
    cur = get_db_cursor(con)
    try:
        cur.execute('UPDATE tickets SET title = ? WHERE id = ?', (new_title, ticket_id))
        con.commit()
    finally:
        close_db_connection(con)

def update_ticket_description(ticket_id, new_description):
    con = get_db_connection()
    cur = get_db_cursor(con)
    try:
        cur.execute('UPDATE tickets SET description = ? WHERE id = ?', (new_description, ticket_id))
        con.commit()
    finally:
        close_db_connection(con)

def delete_ticket(ticket_id):
    con = get_db_connection()
    cur = get_db_cursor(con)
    try:
        cur.execute('DELETE FROM tickets WHERE id = ?', (ticket_id,))
        con.commit()
    finally:
        close_db_connection(con)