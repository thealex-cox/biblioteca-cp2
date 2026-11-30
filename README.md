# Biblioteca

Componente práctico 2 de Gestión de la Configuración de Software (UNEMI).
Un solo código, dos variantes.

| Característica | Básica | Premium |
|---|---|---|
| Libros y préstamos | Sí | Sí |
| Búsqueda | No | Sí |
| Reportes | No | Sí |
| Exportación | No | Sí |

## Ejecutar (PowerShell)

```powershell
pip install -r requirements.txt
pytest -v
python variantes.py
$env:VARIANTE = "premium"
flask --app "app:crear_app()" run
```

Ramas: `main` (estable), `develop` (integración) y `feature/*` (cada cambio).
