# PROYECTO DE PRÁCTICA PRE-CS50X. Generado con Qwen Coder para estudio. Autor revisará, ejecutará y adaptará cada módulo.
"""
Inicializador de Base de Datos

📘 CS50 Concept: Database Initialization -> Creación y configuración inicial de BD
📘 CS50 Concept: Script Execution -> Ejecución de scripts SQL desde Python
"""

import sqlite3
import os

DATABASE = 'validator.db'
SCHEMA_FILE = 'schema.sql'


def init_database():
    """
    📘 CS50 Concept: File I/O -> Lectura de archivo SQL y ejecución en SQLite

    Esta función:
    1. Lee el schema.sql
    2. Conecta a la base de datos
    3. Ejecuta el script SQL
    4. Confirma los cambios
    """
    # Verificar que existe el schema
    if not os.path.exists(SCHEMA_FILE):
        print(f"❌ Error: No se encuentra {SCHEMA_FILE}")
        return False

    try:
        # 📘 CS50 Concept: Database Connection -> Conexión a SQLite
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        # Leer schema
        with open(SCHEMA_FILE, 'r', encoding='utf-8') as f:
            schema_sql = f.read()

        # 📘 CS50 Concept: SQL Execution -> Ejecutar múltiples statements SQL
        cursor.executescript(schema_sql)
        conn.commit()

        print("✅ Base de datos inicializada correctamente")
        print(f"   - Archivo: {DATABASE}")
        print(f"   - Tablas: users, validations")
        print(f"   - Índices: idx_user_id, idx_verdict, idx_category, idx_created_at")

        conn.close()
        return True

    except sqlite3.Error as e:
        print(f"❌ Error de SQLite: {e}")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False


if __name__ == '__main__':
    print("🚀 Inicializando base de datos...")
    success = init_database()

    if success:
        print("\n📝 Ahora puedes ejecutar: flask run")
    else:
        print("\n⚠️  Revisa los errores arriba")
        exit(1)
