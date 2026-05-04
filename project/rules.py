# PROYECTO DE PRÁCTICA PRE-CS50X. Generado con Qwen Coder para estudio. Autor revisará, ejecutará y adaptará cada módulo.

import re

# 📘 CS50 Concept: Modularization -> Separación de la lógica de negocio en un módulo independiente para mantener app.py limpio.

def validate(data: dict) -> dict:
    """
    Motor de validación determinista.
    Recibe un diccionario con datos de usuario y proyecto.
    Retorna: {"verdict": str, "score": int, "details": list[str]}
    
    📘 CS50 Concept: Algorithmic Logic -> Implementación de reglas fijas secuenciales sin ambigüedad.
    """
    details = []
    score = 100
    has_critical_error = False

    # --- 1. Validación de Usuario (Seguridad) ---
    username = data.get("username", "").strip()
    email = data.get("email", "").strip()
    password = data.get("password", "")

    if not username or len(username) < 3:
        details.append("❌ Usuario inválido: Mínimo 3 caracteres.")
        score -= 20
    elif not re.match(r"^[a-zA-Z0-9_]+$", username):
        details.append("❌ Usuario inválido: Solo letras, números y guiones bajos.")
        score -= 20

    if not email or not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        details.append("❌ Email inválido: Formato incorrecto.")
        score -= 20

    if not password or len(password) < 8:
        details.append("❌ Contraseña débil: Mínimo 8 caracteres.")
        score -= 20
    elif not re.search(r"[A-Z]", password) or not re.search(r"[0-9]", password):
        details.append("❌ Contraseña débil: Debe incluir mayúsculas y números.")
        score -= 15

    # --- 2. Validación de Proyecto/Solicitud (Lógica de Negocio) ---
    title = data.get("title", "").strip()
    try:
        budget = float(data.get("budget", 0))
    except (ValueError, TypeError):
        budget = -1  # Valor inválido forzado
    
    category = data.get("category", "").strip()

    # Regla: Título > 5 letras
    if not title or len(title) <= 5:
        details.append("❌ Título inválido: Debe tener más de 5 caracteres.")
        score -= 15
        has_critical_error = True

    # Regla: Presupuesto > 0
    if budget <= 0:
        details.append("❌ Presupuesto inválido: Debe ser mayor a 0.")
        score -= 15
        has_critical_error = True
    elif budget > 1000000:
        details.append("⚠️ Advertencia: Presupuesto muy alto, requiere revisión manual.")
        score -= 5  # Penalización leve por riesgo

    # Regla: Categoría obligatoria
    if not category or category == "select":
        details.append("❌ Categoría requerida: Seleccione una opción válida.")
        score -= 15
        has_critical_error = True

    # Determinación del Veredicto Final
    if score >= 80 and not has_critical_error:
        verdict = "APPROVED"
        if not details:
            details.append("✅ ¡Solicitud aprobada exitosamente!")
    else:
        verdict = "REJECTED"
        # Asegurar que haya al menos un mensaje si está vacío
        if not details:
            details.append("❌ Solicitud rechazada por criterios generales.")
        details.insert(0, f"🛑 Estado: {verdict}")

    # Normalizar score (no menor a 0)
    score = max(0, score)

    return {
        "verdict": verdict,
        "score": score,
        "details": details
    }
