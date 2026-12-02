import sqlite3
from app.config import DATABASE_PATH

def get_db():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, email TEXT UNIQUE, password_hash TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
    conn.execute("""CREATE TABLE IF NOT EXISTS documents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER, filename TEXT, file_path TEXT, status TEXT, summary TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
    conn.execute("""CREATE TABLE IF NOT EXISTS chats (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER, question TEXT, answer TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
    conn.commit()
    conn.close()

def create_user(name, email, password_hash):
    conn = get_db()
    cur = conn.execute("INSERT INTO users (name,email,password_hash) VALUES (?,?,?)", (name,email,password_hash))
    conn.commit(); uid = cur.lastrowid; conn.close()
    return uid

def get_user_by_email(email):
    conn = get_db(); row = conn.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone(); conn.close()
    return dict(row) if row else None

def get_user_by_id(user_id):
    conn = get_db(); row = conn.execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone(); conn.close()
    return dict(row) if row else None

def save_document(user_id, filename, file_path, status):
    conn = get_db()
    cur = conn.execute("INSERT INTO documents (user_id,filename,file_path,status) VALUES (?,?,?,?)", (user_id,filename,file_path,status))
    conn.commit(); did = cur.lastrowid; conn.close()
    return did

def get_documents_by_user(user_id):
    conn = get_db(); rows = conn.execute("SELECT * FROM documents WHERE user_id=? ORDER BY id DESC", (user_id,)).fetchall(); conn.close()
    return [dict(r) for r in rows]

def get_document_by_id(doc_id, user_id):
    conn = get_db(); row = conn.execute("SELECT * FROM documents WHERE id=? AND user_id=?", (doc_id,user_id)).fetchone(); conn.close()
    return dict(row) if row else None

def update_document_status(doc_id, status, summary=None):
    conn = get_db(); conn.execute("UPDATE documents SET status=?, summary=? WHERE id=?", (status,summary,doc_id)); conn.commit(); conn.close()

def delete_document(doc_id, user_id):
    conn = get_db(); conn.execute("DELETE FROM documents WHERE id=? AND user_id=?", (doc_id,user_id)); conn.commit(); conn.close()

def save_chat(user_id, question, answer):
    conn = get_db(); conn.execute("INSERT INTO chats (user_id,question,answer) VALUES (?,?,?)", (user_id,question,answer)); conn.commit(); conn.close()

def get_chat_history(user_id):
    conn = get_db(); rows = conn.execute("SELECT * FROM chats WHERE user_id=? ORDER BY id DESC LIMIT 20", (user_id,)).fetchall(); conn.close()
    return [dict(r) for r in rows]

init_db()