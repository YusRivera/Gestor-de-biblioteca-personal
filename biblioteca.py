import sqlite3

DB_NAME = 'biblioteca_personal.db'

def conectar_db():
    """Establece la conexión con la base de datos."""
    return sqlite3.connect(DB_NAME)

def inicializar_db():
    """Crea la tabla de libros si no existe."""
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS libros (
            id INTEGER PRIMARY KEY,
            titulo TEXT NOT NULL,
            autor TEXT NOT NULL,
            genero TEXT,
            leido BOOLEAN NOT NULL -- 1 para leído, 0 para no leído
        )
    ''')
    conn.commit()
    conn.close()

def agregar_libro(titulo, autor, genero, leido):
    """Agrega un nuevo libro a la base de datos."""
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO libros (titulo, autor, genero, leido) VALUES (?, ?, ?, ?)",
            (titulo, autor, genero, leido)
        )
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(f"Error al agregar libro: {e}")
        return False
    finally:
        conn.close()

def obtener_todos_los_libros():
    """Devuelve un listado de todos los libros."""
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT id, titulo, autor, genero, leido FROM libros ORDER BY titulo")
    libros = cursor.fetchall()
    conn.close()
    return libros

def actualizar_libro(id, titulo, autor, genero, leido):
    """Actualiza la información de un libro existente."""
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "UPDATE libros SET titulo = ?, autor = ?, genero = ?, leido = ? WHERE id = ?",
            (titulo, autor, genero, leido, id)
        )
        conn.commit()
        return cursor.rowcount > 0 
    except sqlite3.Error as e:
        print(f"Error al actualizar libro: {e}")
        return False
    finally:
        conn.close()

def eliminar_libro(id):
    """Elimina un libro por su ID."""
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM libros WHERE id = ?", (id,))
        conn.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"Error al eliminar libro: {e}")
        return False
    finally:
        conn.close()

def buscar_libros(termino):
    """Busca libros por título, autor o género."""
    conn = conectar_db()
    cursor = conn.cursor()
    termino_busqueda = f'%{termino}%'
    cursor.execute(
        "SELECT id, titulo, autor, genero, leido FROM libros WHERE titulo LIKE ? OR autor LIKE ? OR genero LIKE ? ORDER BY titulo",
        (termino_busqueda, termino_busqueda, termino_busqueda)
    )
    libros = cursor.fetchall()
    conn.close()
    return libros