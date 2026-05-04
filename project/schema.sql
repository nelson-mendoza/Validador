-- PROYECTO DE PRÁCTICA PRE-CS50X. Generado con Qwen Coder para estudio. Autor revisará, ejecutará y adaptará cada módulo.

-- 📘 CS50 Concept: Database Schema Design -> Definición estructural de tablas, restricciones e índices para integridad relacional.
-- Se elimina la tabla anterior si existe para permitir una migración limpia en este entorno de práctica.
DROP TABLE IF EXISTS validations;
DROP TABLE IF EXISTS users;

-- Tabla de Usuarios: Almacena credenciales seguras.
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 📘 CS50 Concept: Relational Data -> Tabla principal que almacena el historial de validaciones (Solicitudes/Proyectos).
-- Incluye campos específicos de negocio (presupuesto, categoría) además de los de seguridad.
CREATE TABLE validations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    input_data TEXT NOT NULL,        -- JSON o texto plano de los datos enviados
    title TEXT,                      -- Título del proyecto/solicitud
    budget REAL,                     -- Presupuesto (número decimal)
    category TEXT,                   -- Categoría seleccionada
    verdict TEXT NOT NULL,           -- 'APPROVED' o 'REJECTED'
    score INTEGER NOT NULL,          -- Puntaje 0-100
    details TEXT NOT NULL,           -- Lista de mensajes de error/éxito (separados por |)
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- 📘 CS50 Concept: Indexing -> Creación de índices para acelerar consultas frecuentes (búsquedas y filtrados).
CREATE INDEX idx_user_id ON validations(user_id);
CREATE INDEX idx_verdict ON validations(verdict);
CREATE INDEX idx_category ON validations(category);
CREATE INDEX idx_created_at ON validations(created_at);
