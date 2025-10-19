### Registro Scout - Aplicación de gestión de avances

Aplicación web para registrar y consultar la "hoja de vida" de chicos y chicas de un grupo scout: datos personales, eventos (campamentos, salidas, insignias, etc.) y soporte multimedia asociado por fecha.

### Características
- Autenticación con sesión y rol de administrador
- CRUD de personas con campos solicitados
- Eventos por persona con categorías y fechas
- Carga de fotos y videos por evento
- Vista de "hoja de vida" con cronología y multimedia
- Panel admin para crear usuarios y alternar permisos de admin

### Requisitos
- Python 3.10+

### Instalación
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Inicialice la base de datos (SQLite por defecto en `instance/app.db`):
```bash
python -c "from app import create_app; from app.extensions import db; app=create_app();\nfrom app import models;\napp.app_context().push(); db.create_all()"
```

Cree un usuario administrador inicial:
```bash
export FLASK_APP=wsgi.py
flask create-admin  # usa ADMIN_USER/ADMIN_PASS de .env si los define
```

Ejecutar en desarrollo:
```bash
python wsgi.py  # http://localhost:8000
```

### Notas
- Subidas se guardan en `uploads/` (configurable por `UPLOAD_FOLDER`).
- Archivos se sirven vía `/media/<ruta_relativa>`.
- Para producción, use un servidor WSGI (gunicorn) y sirva `uploads/` estáticamente.
