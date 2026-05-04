# Validador Determinista de Reglas Fijas

## Proyecto de Práctica para CS50x

### 🎯 Propósito

Este proyecto es una aplicación web full-stack diseñada exclusivamente para **estudio avanzado y preparación académica** de los conceptos fundamentales enseñados en CS50x (Introduction to Computer Science de Harvard). Implementa un sistema de validación determinista que demuestra dominio de:

- Lógica algorítmica y validación de datos
- Bases de datos relacionales con SQL
- Protocolo HTTP y arquitectura REST
- Gestión de sesiones y autenticación
- Manipulación del DOM y JavaScript vanilla
- Arquitectura limpia y separación de responsabilidades

---

## 📋 Tabla de Contenidos

1. [Arquitectura del Sistema](#arquitectura-del-sistema)
2. [Estructura de Archivos](#estructura-de-archivos)
3. [Decisiones Técnicas](#decisiones-técnicas)
4. [Trade-offs Considerados](#trade-offs-considerados)
5. [Guía de Ejecución](#guía-de-ejecución)
6. [Mapa de Estudio CS50](#mapa-de-estudio-cs50)
7. [Ejercicios de Práctica](#ejercicios-de-práctica)

---

## 🏗️ Arquitectura del Sistema

### Vista General

```
┌─────────────────────────────────────────────────────────────┐
│                      CLIENTE (Navegador)                     │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │   HTML/CSS  │  │  JavaScript │  │   LocalStorage      │  │
│  │  Templates  │  │   Vanilla   │  │   (Caché Offline)   │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            ↕ HTTP/REST
┌─────────────────────────────────────────────────────────────┐
│                    SERVIDOR (Flask/Python)                   │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │    Rutas    │  │   Sesiones  │  │   Motor de Reglas   │  │
│  │   (app.py)  │  │  (Seguras)  │  │    (rules.py)       │  │
│  └─────────────┘  └─────────────┘  └─────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                            ↕ SQL
┌─────────────────────────────────────────────────────────────┐
│                  BASE DE DATOS (SQLite3)                     │
│  ┌─────────────┐  ┌─────────────┐                           │
│  │   users     │  │ validations │                           │
│  │  (usuarios) │  │  (historial)│                           │
│  └─────────────┘  └─────────────┘                           │
└─────────────────────────────────────────────────────────────┘
```

### Flujo de Datos

1. **Autenticación**: El usuario se registra/inicia sesión → credenciales validadas → hash de contraseña verificado → sesión creada
2. **Validación**: Formulario enviado → datos sanitizados → reglas aplicadas → puntaje calculado → resultado guardado
3. **Historial**: Consulta SQL con JOIN → estadísticas con GROUP BY → renderizado en tabla → exportación CSV opcional

---

## 📁 Estructura de Archivos

```
project/
├── app.py              # Backend Flask: rutas, sesiones, controladores
├── init_db.py          # Inicialización de base de datos
├── schema.sql          # Schema relacional con tablas e índices
├── rules.py            # Motor de validación determinista (lógica pura)
├── templates/
│   ├── layout.html     # Plantilla base con herencia Jinja2
│   ├── login.html      # Formulario de autenticación
│   ├── register.html   # Registro de usuarios
│   ├── index.html      # Formulario principal de validación
│   ├── result.html     # Visualización de resultados
│   └── history.html    # Historial con estadísticas
└── static/
    ├── style.css       # Estilos CSS3 con variables y responsive
    └── script.js       # JavaScript vanilla con Fetch API
```

---

## ⚙️ Decisiones Técnicas

### 1. **Flask sobre Django**
- **Razón**: Flask es minimalista y explícito, ideal para aprender fundamentos HTTP sin abstracciones mágicas
- **Beneficio educativo**: Cada ruta, cada función, cada conexión a BD es visible y comprensible

### 2. **SQLite3 sobre PostgreSQL**
- **Razón**: SQLite no requiere servidor externo, es autocontenido y perfecto para desarrollo/estudio
- **Beneficio educativo**: SQL es portable; los conceptos aprendidos se transfieren a cualquier RDBMS

### 3. **SQL Parametrizado sobre ORM**
- **Razón**: Escribir SQL explícito enseña prevención de inyección SQL y optimización de consultas
- **Beneficio educativo**: Comprenderás qué hace realmente un ORM cuando lo uses después

### 4. **JavaScript Vanilla sobre Frameworks**
- **Razón**: React/Vue abstraen manipulación del DOM; aprender vanilla primero construye fundamentos sólidos
- **Beneficio educativo**: Entenderás qué problema resuelven los frameworks y cuándo usarlos

### 5. **CSS Variables sobre Preprocesadores**
- **Razón**: CSS nativo moderno soporta variables; evita complejidad innecesaria de Sass/Less
- **Beneficio educativo**: Mantienes el stack simple y enfocado en conceptos, no herramientas

### 6. **werkzeug.security para Hashing**
- **Razón**: Implementar criptografía desde cero es peligroso; usa librerías probadas
- **Beneficio educativo**: Aprendes el concepto de hashing sin los riesgos de implementación casera

---

## ⚖️ Trade-offs Considerados

| Decisión | Ventaja | Desventaja |
|----------|---------|------------|
| Sin ORM | Control total, aprendizaje profundo | Más código boilerplate |
| SQLite | Cero configuración, portátil | No escala a producción masiva |
| Sessions en servidor | Seguro, estándar | Requiere almacenamiento server-side |
| LocalStorage | Simple, sin dependencias | Limitado a ~5MB, no seguro |
| Fetch API | Nativo, promises | Menos features que axios |
| Jinja2 templating | Integrado con Flask | Curva de aprendizaje inicial |

---

## 🚀 Guía de Ejecución

### Paso 1: Crear Entorno Virtual
```bash
cd project
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# o: venv\Scripts\activate  # Windows
```

### Paso 2: Instalar Dependencias
```bash
pip install flask
```

### Paso 3: Inicializar Base de Datos
```bash
python init_db.py
```

### Paso 4: Ejecutar Servidor
```bash
flask run
# O para acceso externo: flask run --host=0.0.0.0
```

### Paso 5: Probar la Aplicación
1. Abre `http://localhost:5000`
2. Registra un usuario (ej: `testuser`, contraseña: `password123`)
3. Inicia sesión
4. Completa el formulario de validación
5. Revisa el historial y exporta CSV

---

## 📚 Mapa de Estudio CS50

### Por Archivo

#### `app.py`
| Concepto CS50 | Líneas/Función | Descripción |
|---------------|----------------|-------------|
| HTTP Methods | `@app.route('/login', methods=['GET', 'POST'])` | GET muestra formulario, POST procesa datos |
| Sessions | `session['user_id'] = user['id']` | Almacenamiento seguro de estado entre requests |
| SQL Injection Prevention | `execute('SELECT ... WHERE username = ?', (username,))` | Parámetros parametrizados previenen ataques |
| Password Hashing | `check_password_hash(user['password_hash'], password)` | Verificación segura sin exponer contraseña |
| Error Handling | `try/except sqlite3.Error` | Manejo graceful de fallos de BD |

#### `rules.py`
| Concepto CS50 | Líneas/Función | Descripción |
|---------------|----------------|-------------|
| Algorithm Design | `def validate(data: dict) -> dict` | Función pura: mismo input → mismo output |
| Input Validation | `_validate_username()`, `_validate_email()` | Validación defensiva en múltiples capas |
| Regular Expressions | `re.match(pattern, username)` | Patrones para validación de formato |
| Type Conversion | `int(age)` con try/except | Conversión segura con manejo de errores |

#### `schema.sql`
| Concepto CS50 | Línea | Descripción |
|---------------|-------|-------------|
| Primary Key | `id INTEGER PRIMARY KEY AUTOINCREMENT` | Identificador único por fila |
| Foreign Key | `FOREIGN KEY (user_id) REFERENCES users(id)` | Integridad referencial entre tablas |
| Indexing | `CREATE INDEX idx_validations_user_id` | Optimización de consultas frecuentes |
| Constraints | `NOT NULL UNIQUE` | Reglas de integridad de datos |

#### `templates/*.html`
| Concepto CS50 | Elemento | Descripción |
|---------------|----------|-------------|
| Template Inheritance | `{% extends "layout.html" %}` | Reutilización de estructura común |
| Conditional Rendering | `{% if session.user_id %}` | Lógica condicional en templates |
| Loops | `{% for validation in validations %}` | Iteración sobre colecciones |
| Form Security | `<input type="password">` | Ocultamiento de datos sensibles |

#### `static/script.js`
| Concepto CS50 | Función | Descripción |
|---------------|---------|-------------|
| DOM Manipulation | `document.querySelector()` | Selección y modificación de elementos |
| Event Handling | `addEventListener('submit', ...)` | Respuesta a interacciones del usuario |
| Fetch API | `fetch(url, {method: 'POST'})` | Peticiones HTTP asíncronas |
| LocalStorage | `localStorage.setItem()` | Persistencia en cliente |

#### `static/style.css`
| Concepto CS50 | Técnica | Descripción |
|---------------|---------|-------------|
| CSS Variables | `--color-primary: #2563eb` | Centralización de valores |
| Flexbox | `display: flex` | Layout flexible y responsive |
| Media Queries | `@media (max-width: 640px)` | Adaptación a diferentes pantallas |
| Accessibility | `:focus { outline: ... }` | Navegación por teclado visible |

---

## 🎯 Ejercicios de Práctica

### Nivel Básico 🔰

**Objetivo**: Familiarizarse con la estructura básica

1. **Modificar mensajes de error**: Cambia todos los mensajes flash en `app.py` para que usen un tono diferente (ej: más formal o más casual)
2. **Agregar campo obligatorio**: Añade un campo "teléfono" al formulario con validación básica (solo números, 10 dígitos)
3. **Cambiar colores**: Modifica las variables CSS en `style.css` para crear un tema oscuro

### Nivel Intermedio 🔶

**Objetivo**: Comprender flujo de datos y validación

1. **Nueva regla de validación**: En `rules.py`, agrega una regla que penalice emails de dominios específicos (ej: `@tempmail.com`)
2. **Consulta SQL personalizada**: En `history()`, añade una consulta que muestre el puntaje máximo obtenido por el usuario
3. **Mejora UX en JavaScript**: Agrega un contador de caracteres en tiempo real para el campo username

### Nivel Avanzado 🔴

**Objetivo**: Dominar arquitectura y seguridad

1. **Rate limiting**: Implementa un límite de 5 validaciones por minuto por usuario usando una tabla adicional en SQL
2. **API RESTful**: Crea una ruta `/api/validate` que acepte JSON y retorne JSON (sin templates), útil para consumo desde otras apps
3. **Auditoría de seguridad**: Revisa TODO el código en busca de vulnerabilidades potenciales (XSS, CSRF, etc.) y documenta cómo las preveniste o cómo las mitigarías

---

## 🔐 Seguridad Implementada

1. **Contraseñas hasheadas**: Usando `werkzeug.security.generate_password_hash()`
2. **SQL parametrizado**: Todas las consultas usan `?` en lugar de f-strings
3. **Validación en backend**: Nunca confíes en validación solo del cliente
4. **Sessions seguras**: Clave secreta generada con `os.urandom(24)`
5. **Escapado automático**: Jinja2 escapa HTML por defecto en templates

---

## 📊 Cómo Usar Este Proyecto para Estudiar CS50

### Semana a Semana

| Semana CS50 | Archivo a Estudiar | Actividad Sugerida |
|-------------|-------------------|-------------------|
| Semana 1 (C) | `rules.py` | Traza la lógica de validación como si fuera pseudocódigo C |
| Semana 2 (Arrays) | `rules.py` | Analiza las listas de países permitidos como arrays |
| Semana 3 (Algoritmos) | `rules.py` | Evalúa la complejidad de cada función de validación |
| Semana 4 (Memoria) | `app.py` | Entiende cómo se manejan las sesiones en memoria |
| Semana 5 (Estructuras) | `schema.sql` | Modela las tablas como structs en C |
| Semana 6 (Python) | Todo el proyecto | Este proyecto YA está en Python ¡apréndelo! |
| Semana 7 (SQL) | `schema.sql`, `app.py` | Practica JOINs, GROUP BY, índices |
| Semana 8 (HTML/CSS/JS) | `templates/`, `static/` | Modifica el frontend sin romper funcionalidad |
| Semana 9 (Flask) | `app.py` | Crea nuevas rutas y entiende el request/response cycle |

### Método de Estudio Recomendado

1. **Primera pasada**: Ejecuta el proyecto sin modificar nada. Úsalo como usuario.
2. **Segunda pasada**: Lee cada archivo completo. No edites, solo comprende.
3. **Tercera pasada**: Modifica algo pequeño (colores, textos). Rompe y arregla.
4. **Cuarta pasada**: Agrega una feature nueva desde cero.
5. **Quinta pasada**: Refactoriza algo existente manteniendo funcionalidad.

---

## 🛠️ Extensibilidad

Este proyecto está diseñado para ser extendido. Ideas:

- **Multi-language**: Agrega soporte para inglés/español con un diccionario de traducciones
- **Roles de usuario**: Admin vs usuario regular con permisos diferenciados
- **Reglas configurables**: Permite a usuarios definir sus propias reglas de validación
- **Gráficas**: Usa Chart.js para visualizar estadísticas de validaciones
- **Docker**: Conteneriza la aplicación para deployment fácil

---

## 📝 Licencia y Uso

Este proyecto es **exclusivamente educativo**. Úsalo para:
- ✅ Prepararte para CS50x
- ✅ Entender fundamentos de desarrollo web
- ✅ Practicar antes de proyectos personales
- ✅ Enseñar a otros estudiantes

No lo uses para:
- ❌ Producción real sin auditoría de seguridad
- ❌ Proyectos comerciales sin modificaciones significativas
- ❌ Hacer tu tarea de CS50 (¡aprende, no copies!)

---

## 🤝 Contribuciones Educativas

Si encuentras bugs o mejoras pedagógicas:
1. Documenta qué concepto CS50 se ve reforzado
2. Mantén el código simple y legible
3. Agrega comentarios explicativos
4. No agregues dependencias innecesarias

---

**Proyecto generado con Qwen Coder para estudio académico.**  
*Autor revisará, ejecutará y adaptará cada módulo.*
