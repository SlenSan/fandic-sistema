# FANDIC — Sistema de Gestión v2

---

## Para los administradores — ¿Cómo usar el sistema?

### Cada vez que quieran usar FANDIC:

1. Haga doble clic en **"INICIAR FANDIC.bat"**
2. Espere unos segundos — el sistema se abre solo en el navegador
3. Al terminar, haga doble clic en **"DETENER FANDIC.bat"**

> Los datos (informes, proyectos, usuarios) quedan siempre guardados
> en la carpeta `data/` dentro del proyecto.

---

## Para el desarrollador — Instalación inicial

Antes de entregar, hacer una sola vez en el computador de la fundación:

### Requisitos
- **Python 3.10+** — https://www.python.org/downloads/
  - Durante la instalación marcar ✅ "Add Python to PATH"
- **MongoDB Community** — https://www.mongodb.com/try/download/community
  - Instalar con las opciones por defecto

### Verificar que todo quedó bien
Abrir el Símbolo del sistema (CMD) y ejecutar:
```
python --version
mongod --version
```
Si ambos muestran un número de versión, está todo listo.

### Primera ejecución
1. Copiar la carpeta del proyecto en el computador
2. Doble clic en `INICIAR FANDIC.bat`
   - La primera vez instala las dependencias de Python automáticamente
3. Crear la primera cuenta de administrador desde el navegador
4. Mostrarle al administrador los dos archivos `.bat`

---

## Estructura del proyecto
```
fandic-v2/
├── INICIAR FANDIC.bat    ← Doble clic para encender
├── DETENER FANDIC.bat    ← Doble clic para apagar
├── data/                 ← Base de datos (se crea automáticamente)
│   └── db/
├── frontend/             ← Interfaz web
│   ├── index.html
│   ├── assets/
│   ├── css/
│   ├── js/
│   └── pages/
└── backend/              ← Servidor Flask
    ├── app.py
    ├── config.py
    ├── routes/
    └── uploads/          ← Archivos subidos (informes, evidencias)
```

---

## Información técnica
- **Backend:** Python + Flask + PyMongo  
- **Base de datos:** MongoDB (puerto 27017)  
- **Frontend:** HTML/CSS/JS  
- **Puerto backend:** 5000  
- **Límite de archivos:** 1 GB por archivo
