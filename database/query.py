from .connect import get_connect

def create_table():
    sql = """
    CREATE TABLE IF NOT EXISTS users(
        id SERIAL PRIMARY KEY,
        chat_id BIGINT NOT NULL UNIQUE,
        name VARCHAR(50) NOT NULL,
        username VARCHAR(50),
        phone VARCHAR(50) NOT NULL UNIQUE,
        is_admin BOOL DEFAULT FALSE
    );

    CREATE TABLE IF NOT EXISTS books(
        id SERIAL PRIMARY KEY,
        title VARCHAR(100) NOT NULL,
        description TEXT,
        author VARCHAR(50) NOT NULL,
        genre VARCHAR(50) NOT NULL,
        price BIGINT NOT NULL,
        quantity INT DEFAULT 1
    );

    CREATE TABLE IF NOT EXISTS orders(
        id BIGSERIAL PRIMARY KEY,
        book_id BIGINT REFERENCES books(id),
        user_id BIGINT REFERENCES users(id),
        price BIGINT NOT NULL,
        quantity BIGINT NOT NULL DEFAULT 1,
        status VARCHAR(50) DEFAULT 'new',
        created_at TIMESTAMP DEFAULT NOW()
    );
    """

    with get_connect() as db:
        with db.cursor() as dbc:
            dbc.execute(sql)
            db.commit()

create_table()
