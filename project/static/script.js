# PROYECTO DE PRÁCTICA PRE-CS50X. Generado con Qwen Coder para estudio. Autor revisará, ejecutará y adaptará cada módulo.
/**
 * Script Principal - Validador Determinista
 * 
 * 📘 CS50 Concept: DOM Manipulation -> Modificación dinámica del DOM
 * 📘 CS50 Concept: Event Handling -> Manejo de eventos del usuario
 * 📘 CS50 Concept: Fetch API -> Peticiones HTTP asíncronas
 * 📘 CS50 Concept: LocalStorage -> Almacenamiento persistente en cliente
 */

(function() {
    'use strict';
    
    // ============================================
    // CONFIGURACIÓN GLOBAL
    // ============================================
    const CONFIG = {
        cacheKey: 'validationCache',
        maxCacheItems: 5,
        selectors: {
            validateForm: '#validateForm',
            loadingIndicator: '#loadingIndicator',
            cacheList: '#cacheList'
        }
    };
    
    // ============================================
    // UTILIDADES
    // ============================================
    
    /**
     * 📘 CS50 Concept: Helper Functions -> Funciones utilitarias reutilizables
     */
    const utils = {
        /**
         * Guarda datos en localStorage con manejo de errores
         * 📘 CS50 Concept: Error Handling -> Try/catch para operaciones que pueden fallar
         */
        saveToCache: function(key, data) {
            try {
                localStorage.setItem(key, JSON.stringify(data));
                return true;
            } catch (e) {
                console.error('Error guardando en caché:', e);
                return false;
            }
        },
        
        /**
         * Obtiene datos de localStorage con parsing seguro
         */
        getFromCache: function(key, defaultValue) {
            try {
                const item = localStorage.getItem(key);
                return item ? JSON.parse(item) : defaultValue;
            } catch (e) {
                console.error('Error leyendo caché:', e);
                return defaultValue;
            }
        },
        
        /**
         * Formatea fecha para visualización legible
         * 📘 CS50 Concept: Date Formatting -> Presentación amigable de fechas
         */
        formatDate: function(isoString) {
            const date = new Date(isoString);
            return date.toLocaleString('es-ES', {
                year: 'numeric',
                month: 'short',
                day: 'numeric',
                hour: '2-digit',
                minute: '2-digit'
            });
        }
    };
    
    // ============================================
    // MANEJO DEL FORMULARIO DE VALIDACIÓN
    // ============================================
    
    /**
     * Inicializa el formulario de validación con Fetch API
     * 📘 CS50 Concept: AJAX -> Envío asíncrono sin recargar página
     */
    function initValidateForm() {
        const form = document.querySelector(CONFIG.selectors.validateForm);
        if (!form) return;
        
        const loadingIndicator = document.querySelector(CONFIG.selectors.loadingIndicator);
        
        form.addEventListener('submit', function(e) {
            e.preventDefault();
            
            // Mostrar indicador de carga
            if (loadingIndicator) {
                loadingIndicator.style.display = 'block';
            }
            
            // Deshabilitar botón para evitar doble envío
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
            }
            
            // 📘 CS50 Concept: FormData -> Construcción automática de datos del form
            const formData = new FormData(form);
            
            // 📘 CS50 Concept: Fetch API -> Petición POST asíncrona
            fetch(form.action, {
                method: 'POST',
                body: formData,
                headers: {
                    'X-Requested-With': 'XMLHttpRequest'
                },
                credentials: 'same-origin'
            })
            .then(function(response) {
                // 📘 CS50 Concept: HTTP Status Codes -> Verificar respuesta exitosa
                if (!response.ok) {
                    throw new Error('Error en la respuesta del servidor: ' + response.status);
                }
                return response.text();
            })
            .then(function(html) {
                // Reemplazar documento completo con resultado
                // 📘 CS50 Concept: DOM Replacement -> Navegación mediante reemplazo
                document.open();
                document.write(html);
                document.close();
            })
            .catch(function(error) {
                // 📘 CS50 Concept: Error Handling -> Manejo graceful de errores
                console.error('Error:', error);
                alert('⚠️ Error al procesar la validación. Por favor intenta nuevamente.');
                
                // Restaurar estado del formulario
                if (loadingIndicator) {
                    loadingIndicator.style.display = 'none';
                }
                if (submitBtn) {
                    submitBtn.disabled = false;
                }
            });
        });
    }
    
    // ============================================
    // GESTIÓN DE CACHÉ LOCAL (HISTORIAL OFFLINE)
    // ============================================
    
    /**
     * Carga y muestra el caché local en la página de historial
     * 📘 CS50 Concept: Offline First -> Funcionalidad sin conexión
     */
    function initCacheDisplay() {
        const cacheList = document.querySelector(CONFIG.selectors.cacheList);
        if (!cacheList) return;
        
        // Obtener caché
        const cache = utils.getFromCache(CONFIG.cacheKey, []);
        
        if (cache.length === 0) {
            cacheList.innerHTML = '<p class="no-cache">No hay resultados en caché local</p>';
            return;
        }
        
        // 📘 CS50 Concept: Template Literals -> Construcción dinámica de HTML
        let html = '';
        cache.forEach(function(item) {
            const verdictClass = item.verdict.toLowerCase();
            const formattedDate = utils.formatDate(item.timestamp);
            
            html += `
                <div class="cache-item ${verdictClass}">
                    <span class="cache-verdict">${escapeHtml(item.verdict)}</span>
                    <span class="cache-score">${item.score}/100</span>
                    <span class="cache-date">${formattedDate}</span>
                </div>
            `;
        });
        
        cacheList.innerHTML = html;
    }
    
    /**
     * 📘 CS50 Concept: XSS Prevention -> Escapar HTML para prevenir inyección
     */
    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }
    
    // ============================================
    // GUARDADO AUTOMÁTICO DE RESULTADOS
    // ============================================
    
    /**
     * Guarda resultado actual en caché local si estamos en página de resultado
     * 📘 CS50 Concept: Data Persistence -> Persistencia de datos entre páginas
     */
    function saveCurrentResult() {
        // Buscar datos de resultado en la página
        const resultCard = document.querySelector('.result-card');
        if (!resultCard) return;
        
        const scoreElement = document.querySelector('.score-number');
        const titleElement = document.querySelector('.result-title');
        
        if (!scoreElement || !titleElement) return;
        
        // Extraer datos del DOM
        const score = parseInt(scoreElement.textContent, 10);
        const titleText = titleElement.textContent;
        let verdict = 'REVIEW';
        
        if (titleText.includes('APROBADO')) {
            verdict = 'APPROVED';
        } else if (titleText.includes('RECHAZADO')) {
            verdict = 'REJECTED';
        }
        
        // Crear objeto de resultado
        const resultData = {
            verdict: verdict,
            score: score,
            timestamp: new Date().toISOString(),
            details: [] // Los detalles podrían extraerse del DOM si es necesario
        };
        
        // Obtener caché existente
        let cache = utils.getFromCache(CONFIG.cacheKey, []);
        
        // Agregar al inicio
        cache.unshift(resultData);
        
        // Limitar a máximo items
        if (cache.length > CONFIG.maxCacheItems) {
            cache = cache.slice(0, CONFIG.maxCacheItems);
        }
        
        // Guardar
        utils.saveToCache(CONFIG.cacheKey, cache);
        console.log('✅ Resultado guardado en caché local:', resultData);
    }
    
    // ============================================
    // MEJORAS DE UX
    // ============================================
    
    /**
     * Agrega validación en tiempo real para coincidencia de contraseñas
     * 📘 CS50 Concept: Real-time Validation -> Feedback inmediato al usuario
     */
    function initPasswordValidation() {
        const passwordInput = document.getElementById('password');
        const confirmInput = document.getElementById('confirm');
        
        if (!passwordInput || !confirmInput) return;
        
        confirmInput.addEventListener('input', function() {
            if (this.value !== passwordInput.value) {
                this.setCustomValidity('Las contraseñas no coinciden');
            } else {
                this.setCustomValidity('');
            }
        });
        
        passwordInput.addEventListener('input', function() {
            if (confirmInput.value && this.value !== confirmInput.value) {
                confirmInput.setCustomValidity('Las contraseñas no coinciden');
            } else {
                confirmInput.setCustomValidity('');
            }
        });
    }
    
    /**
     * Auto-focus en primer input de formularios
     * 📘 CS50 Concept: UX Best Practices -> Reducir clics innecesarios
     */
    function initAutoFocus() {
        const firstInput = document.querySelector('form input:not([type="hidden"]):not([type="checkbox"])');
        if (firstInput && document.visibilityState === 'visible') {
            setTimeout(function() {
                firstInput.focus();
            }, 100);
        }
    }
    
    // ============================================
    // INICIALIZACIÓN
    // ============================================
    
    /**
     * 📘 CS50 Concept: DOMContentLoaded -> Ejecutar cuando el DOM está listo
     * Este patrón asegura que todo el HTML esté cargado antes de manipularlo
     */
    document.addEventListener('DOMContentLoaded', function() {
        initValidateForm();
        initCacheDisplay();
        initPasswordValidation();
        initAutoFocus();
        saveCurrentResult();
        
        console.log('🚀 Validador Determinista inicializado');
    });
    
})();
