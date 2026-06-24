# 🎓 Finanzas Bachiller — RDV Systems

**Proyecto SENA 2026** — Técnico en Programación de Software  
Sistema de finanzas personales para estudiantes de bachillerato.

---

## 📋 Descripción

Plataforma web educativa que permite a los estudiantes gestionar sus finanzas personales: registrar ingresos y gastos, generar reportes visuales, agendar clases de educación financiera y recibir notificaciones.

---

## 🧱 Estructura del Proyecto

```
proyecto-sena/
├── frontend/                  # Aplicación web (HTML/CSS/JS)
│   ├── index.html             # Página principal
│   ├── login.html             # Inicio de sesión
│   ├── registro.html          # Registro de usuarios
│   ├── panel.html             # Dashboard del usuario
│   ├── lista.html             # Lista de registros con buscador
│   ├── agendamiento.html      # Agendar clases financieras
│   ├── notificacion.html      # Centro de notificaciones
│   ├── contacto.html          # Contacto y créditos del equipo
│   ├── soporte.html           # Solicitudes de soporte técnico
│   ├── servicios.html         # Catálogo de servicios
│   ├── terminos.html          # Términos y condiciones
│   ├── css/
│   │   ├── header_footer.css  # Header, footer, nav, responsive global
│   │   ├── index.css          # Página principal (hero, stats, cards)
│   │   ├── login.css          # Inicio de sesión
│   │   ├── registra.css       # Registro de usuarios
│   │   ├── panel.css          # Dashboard y sidebar
│   │   ├── agendamiento.css   # Agendamiento de clases
│   │   ├── contacto.css       # Contacto y créditos
│   │   ├── soporte.css        # Soporte técnico
│   │   ├── servicios.css      # Catálogo de servicios
│   │   ├── terminos.css       # Términos y condiciones
│   │   └── estilos.css        # ⚠️ Legacy — no usar, mantener solo por referencia
│   ├── js/
│   │   └── script.js          # Lógica global del frontend
│   ├── img/                   # Imágenes del proyecto
│   └── video/
│       └── institucional.mp4  # Video de fondo institucional
├── backend/                   # API Flask (esqueleto)
│   ├── app.py                 # Rutas y lógica del servidor
│   ├── requirements.txt       # Dependencias Python
│   └── .env.example           # Variables de entorno
└── README.md
```

---

## 🚀 Tecnologías

| Capa       | Tecnología                          |
|------------|-------------------------------------|
| Frontend   | HTML5, CSS3, JavaScript (vanilla)   |
| Backend    | Python 3 + Flask                    |
| BD         | MySQL (pendiente de conexión)       |
| Animaciones| AOS (Animate On Scroll)             |
| Fuentes    | Google Fonts — Inter                |

---

## 🎨 Diseño y Estilo

- **Paleta**: Fondo oscuro `#0f172a` con acentos rojo `#DC2626` y amarillo `#FACC15`
- **Header**: Gradiente azul oscuro a rojo, sticky, glass effect con brillo decorativo
- **Footer**: Fondo oscuro, enlaces con subrayado animado al hover
- **Cards**: Efecto glass con `backdrop-filter: blur()`, hover flotante `translateY(-8px)`
- **Formularios**: Inputs oscuros con borde sutil, foco verde `#10b981`
- **Layout general**: Flexbox, dos columnas en páginas de formularios
- **Responsive**: Breakpoints a 900px (tablet) y 768px (móvil)

---

## 🔐 Credenciales de Prueba (Login)

```
Correo:    adminr123@gmail.com
Contraseña: 123456789
```

---

## 📐 Convenciones de Código

- **Comentarios en español** — todas las secciones documentadas
- **CSS**: Bloques con `/* === TÍTULO === */`, propiedades agrupadas por función
- **JS**: Funciones reutilizables, un solo `DOMContentLoaded`, un solo `scroll`
- **HTML**: Header y footer inyectados dinámicamente por `script.js`

---

## 🛠️ Para Desarrolladores

### Agregar una nueva página:
1. Crear el archivo `.html` en `frontend/`
2. Incluir `<div id="header"></div>` y `<div id="footer"></div>`
3. Crear el CSS en `frontend/css/` y enlazarlo
4. El header/footer se inyectan automáticamente

### Conectar el backend:
Buscar los `TODO:` en `script.js` y `app.py` — están marcados los puntos donde va el `fetch()` a Flask.

### Estructura de formularios:
Todos siguen el mismo patrón:
- `form` con `novalidate` + `id`
- `div.grupo-formulario` con `label` + `input/select/textarea`
- Mensajes de error/éxito con `style.display`
- `event.preventDefault()` + validación + redirección

---

## 📦 Instalación Local

```bash
# Clonar el repositorio
git clone <url>

# Backend
cd backend
python -m venv venv
venv\Scripts\activate    # Windows
pip install -r requirements.txt
python app.py

# Frontend
# Abrir frontend/index.html en el navegador
# O servir con Live Server (VS Code)
```

---

## 👥 Equipo

| Rol               | Nombre                      |
|-------------------|-----------------------------|
| 💻 Desarrollador  | Jonatan Rafael Arlant Cortés |
| 💻 Desarrollador  | Dilman Celis Martínez       |
| 💻 Desarrollador  | Juan José Velandia          |
| 🎓 Institución    | SENA 2026                   |

---

## 📧 Contacto

**Correo**: rdvsystems1012@gmail.com  
**Teléfono**: +57 322 3690657  
**WhatsApp**: +57 322 3690657

---

## 📄 Licencia

Proyecto académico — SENA 2026. Todos los derechos reservados.
