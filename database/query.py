import sqlite3
from .connect import get_connect


def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        chat_id INTEGER NOT NULL UNIQUE,
        name TEXT NOT NULL,
        username TEXT,
        phone TEXT NOT NULL UNIQUE,
        is_admin BOOLEAN DEFAULT 0
    );

    CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        author TEXT NOT NULL,
        genre TEXT NOT NULL,
        price INTEGER NOT NULL,
        quantity INTEGER DEFAULT 1
    );

    CREATE TABLE IF NOT EXISTS orders(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        user_id INTEGER,
        price INTEGER NOT NULL,
        quantity INTEGER DEFAULT 1,
        status TEXT DEFAULT 'new',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(book_id) REFERENCES books(id),
        FOREIGN KEY(user_id) REFERENCES users(id)
    );
    """

    with get_connect() as db:
        db.executescript(sql)
        db.commit()


def save_table(chat_id, fullname, phone, username=None):
    try:
        with get_connect() as db:
            db.execute(
                """
                INSERT OR IGNORE INTO users (chat_id, name, phone, username)
                VALUES (?, ?, ?, ?)
                """,
                (chat_id, fullname, phone, username)
            )
            db.commit()
        return True
    except Exception as e:
        print("❌ save_table xatosi:", e)
        return False


def is_register_by_chat_id(chat_id):
    try:
        with get_connect() as db:
            cur = db.execute("SELECT * FROM users WHERE chat_id = ?", (chat_id,))
            return cur.fetchone()
    except Exception as e:
        print("❌ is_register_by_chat_id xatosi:", e)
        return None


def is_admin(chat_id):
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("SELECT is_admin FROM users WHERE chat_id = ?", (chat_id,))
            result = cur.fetchone()
            return bool(result and result[0])
    except Exception as e:
        print("❌ is_admin xatosi:", e)
        return False


def get_all_users():
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("SELECT name, phone FROM users ORDER BY id DESC")
            rows = cur.fetchall()
            return [{"name": r[0], "phone": r[1]} for r in rows]
    except Exception as e:
        print("❌ get_all_users xatosi:", e)
        return []


def get_all_orders():
    try:
        with get_connect() as db:
            cur = db.cursor()
            cur.execute("""
                SELECT o.id, u.name, b.title, o.quantity, o.price, o.status, o.created_at
                FROM orders o
                JOIN users u ON o.user_id = u.id
                JOIN books b ON o.book_id = b.id
                ORDER BY o.created_at DESC
            """)
            rows = cur.fetchall()
            return [
                {
                    "id": r[0],
                    "user": r[1],
                    "book": r[2],
                    "quantity": r[3],
                    "price": r[4],
                    "status": r[5],
                    "created_at": r[6],
                } for r in rows
            ]
    except Exception as e:
        print("❌ get_all_orders xatosi:", e)
        return []


def set_admin(chat_id):
    try:
        with get_connect() as db:
            db.execute("UPDATE users SET is_admin = 1 WHERE chat_id = ?", (chat_id,))
            db.commit()
        return True
    except Exception as e:
        print("❌ set_admin xatosi:", e)
        return False

if __name__ == "__main__":
    create_table()
    make_chat_id = 6719639308
    with get_connect() as db:
        db.execute("UPDATE users SET is_admin = 1 WHERE chat_id = ?", (make_chat_id,))
        db.commit()
        print(f"✅ {make_chat_id} admin bo‘ldi!")
