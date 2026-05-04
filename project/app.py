# PROYECTO DE PRÁCTICA PRE-CS50X. Generado con Qwen Coder para estudio. Autor revisará, ejecutará y adaptará cada módulo.

import os
import sqlite3
import csv
import io
from flask import Flask, render_template, request, redirect, session, flash, g, url_for, make_response
from werkzeug.security import generate_password_hash, check_password_hash
from rules import validate

# 📘 CS50 Concept: Application Configuration -> Configuración centralizada y constante mágica evitada.
app = Flask(__name__)
app.secret_key = os.urandom(24)  # Clave segura para sesiones

DATABASE = 'database.db'

# 📘 CS50 Concept: Database Connection Management -> Patrón de conexión única por solicitud (Request Context).
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row  # Permite acceso por nombre de columna
    return g.db

@app.teardown_appcontext
def close_db(error):
    db = g.pop('db', None)
    if db is not None:
        db.close()

# 📘 CS50 Concept: Authentication & Session Management -> Protección de rutas y gestión de estado de usuario.
@app.before_request
def require_login():
    allowed_routes = ['login', 'register', 'static']
    if request.endpoint and request.endpoint not in allowed_routes:
        if 'user_id' not in session:
            return redirect(url_for('login'))

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/register', methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        # Validaciones básicas de entrada
        if not username or not password:
            flash("Usuario y contraseña son requeridos.", "danger")
            return redirect(url_for('register'))
        
        if password != confirmation:
            flash("Las contraseñas no coinciden.", "warning")
            return redirect(url_for('register'))

        db = get_db()
        try:
            # 📘 CS50 Concept: SQL Injection Prevention -> Uso de parámetros (?) en lugar de f-strings.
            user_exists = db.execute("SELECT id FROM users WHERE username = ?", (username,)).fetchone()
            if user_exists:
                flash("El usuario ya existe.", "danger")
                return redirect(url_for('register'))

            hashed_pw = generate_password_hash(password)
            db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", (username, hashed_pw))
            db.commit()
            
            flash("Registro exitoso. Por favor inicia sesión.", "success")
            return redirect(url_for('login'))
        except Exception as e:
            flash(f"Error de base de datos: {str(e)}", "danger")
            return redirect(url_for('register'))

    return render_template("register.html")

@app.route('/login', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password")

        if not username or not password:
            flash("Usuario y contraseña son requeridos.", "warning")
            return redirect(url_for('login'))

        db = get_db()
        user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()

        if user and check_password_hash(user['hash'], password):
            session.clear()
            session['user_id'] = user['id']
            session['username'] = user['username']
            return redirect(url_for('index'))
        else:
            flash("Usuario o contraseña inválidos.", "danger")
            return redirect(url_for('login'))

    return render_template("login.html")

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route('/validate', methods=["POST"])
def run_validation():
    """
    Procesa el formulario de validación (Usuario + Proyecto).
    📘 CS50 Concept: HTTP POST Handling -> Recepción de datos, procesamiento lógico y persistencia.
    """
    # Extracción de datos del formulario
    data = {
        "username": session.get('username', ''),
        "email": request.form.get("email", ""),
        "password": request.form.get("password_check", ""), # Campo oculto o visible para demo
        "title": request.form.get("title", ""),
        "budget": request.form.get("budget", ""),
        "category": request.form.get("category", "")
    }

    # Ejecutar motor de reglas
    result = validate(data)

    # Guardar en Base de Datos
    db = get_db()
    try:
        db.execute("""
            INSERT INTO validations (user_id, input_data, title, budget, category, verdict, score, details)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            session['user_id'],
            str(data), # En prod usar JSON real
            data['title'],
            float(data['budget']) if data['budget'] else 0,
            data['category'],
            result['verdict'],
            result['score'],
            " | ".join(result['details'])
        ))
        db.commit()
    except Exception as e:
        flash(f"Error guardando historial: {e}", "danger")

    # Pasar resultados a la plantilla
    return render_template("result.html", result=result, data=data)

@app.route('/history')
def history():
    """
    Muestra historial con estadísticas y filtrado.
    📘 CS50 Concept: Advanced SQL (JOIN, GROUP BY, Aggregates) -> Cálculo de métricas en backend.
    """
    user_id = session['user_id']
    db = get_db()

    # Parámetros de filtrado (Búsqueda)
    search_text = request.args.get('search', '')
    filter_verdict = request.args.get('verdict', '')

    # Construcción dinámica de query segura
    query = "SELECT * FROM validations WHERE user_id = ?"
    params = [user_id]

    if search_text:
        query += " AND (title LIKE ? OR category LIKE ?)"
        search_param = f"%{search_text}%"
        params.extend([search_param, search_param])
    
    if filter_verdict:
        query += " AND verdict = ?"
        params.append(filter_verdict)

    query += " ORDER BY created_at DESC"

    validations = db.execute(query, params).fetchall()

    # 📘 CS50 Concept: Data Aggregation -> Consultas separadas para estadísticas del dashboard.
    stats_query = """
        SELECT 
            COUNT(*) as total,
            SUM(CASE WHEN verdict = 'APPROVED' THEN 1 ELSE 0 END) as approved_count,
            SUM(CASE WHEN verdict = 'REJECTED' THEN 1 ELSE 0 END) as rejected_count,
            ROUND(AVG(score), 1) as avg_score
        FROM validations 
        WHERE user_id = ?
    """
    stats = db.execute(stats_query, [user_id]).fetchone()

    # Estadísticas por categoría (para gráfico)
    cat_query = """
        SELECT category, AVG(score) as avg_score, COUNT(*) as count
        FROM validations 
        WHERE user_id = ? AND category IS NOT NULL AND category != 'select'
        GROUP BY category
        ORDER BY avg_score DESC
    """
    category_stats = db.execute(cat_query, [user_id]).fetchall()

    return render_template("history.html", 
                           validations=validations, 
                           stats=stats, 
                           category_stats=category_stats,
                           current_search=search_text,
                           current_verdict=filter_verdict)

@app.route('/export')
def export_csv():
    """
    Exporta el historial a CSV.
    📘 CS50 Concept: File I/O & MIME Types -> Generación dinámica de archivos descargables.
    """
    db = get_db()
    validations = db.execute(
        "SELECT id, title, category, budget, verdict, score, details, created_at FROM validations WHERE user_id = ? ORDER BY created_at DESC",
        (session['user_id'],)
    ).fetchall()

    si = io.StringIO()
    cw = csv.writer(si)
    # Headers
    cw.writerow(['ID', 'Titulo', 'Categoria', 'Presupuesto', 'Veredicto', 'Puntaje', 'Detalles', 'Fecha'])
    
    # Rows
    for row in validations:
        cw.writerow(row)

    output = make_response(si.getvalue())
    output.headers["Content-Disposition"] = "attachment; filename=historial_proyectos.csv"
    output.headers["Content-type"] = "text/csv"
    return output

if __name__ == "__main__":
    app.run(debug=True)
