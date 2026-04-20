import sqlite3

class DBManager:
    def __init__(self):
        # Conexión al archivo de base de datos
        self.conn = sqlite3.connect("hydroboost.db", check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.crear_tablas()

    def crear_tablas(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE,
                password TEXT
            )
        """)
        self.conn.commit()

    def registrar_usuario(self, user, password):
        try:
            self.cursor.execute("INSERT INTO usuarios (username, password) VALUES (?, ?)", (user, password))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False # El usuario ya existe

    def validar_login(self, user, password):
        self.cursor.execute("SELECT * FROM usuarios WHERE username = ? AND password = ?", (user, password))
        return self.cursor.fetchone() is not None