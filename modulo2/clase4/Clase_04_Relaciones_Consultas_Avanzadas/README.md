# Clase 4 · Relaciones y consultas avanzadas · PostgreSQL local

Proyecto didáctico FastAPI + SQLAlchemy 2 + PostgreSQL instalado localmente. El cuaderno `Clase_04_Relaciones_y_Consultas_Avanzadas.ipynb` explica la clase de 180 minutos, el código, SQL, los resultados esperados y la práctica.

## Antes de empezar en Windows

1. Instale PostgreSQL localmente y conserve la contraseña que asignó al usuario administrador `postgres`. Con el instalador puede incluir pgAdmin y SQL Shell (psql). Compruebe que el servicio PostgreSQL está iniciado en Windows (`services.msc`). En la configuración habitual escucha en `localhost:5432`.
2. Abra pgAdmin; conéctese a su servidor; clic derecho en **Databases → Create → Database...**; escriba `ventas_clase4` y guarde. Si pgAdmin pide clave maestra para su propia interfaz, distíngala de la contraseña del usuario de PostgreSQL.
3. Abra **Query Tool** dentro de `ventas_clase4` y ejecute `SELECT current_database(), current_user, version();`. La primera columna debe decir `ventas_clase4`. Alternativa en SQL Shell (psql): conecte a la base `postgres` y ejecute `CREATE DATABASE ventas_clase4;`; después use `\c ventas_clase4` y `SELECT current_database();`. Si la base ya existe, no repita CREATE DATABASE.
4. Prepare Python 3.10+ en PowerShell, abierto en la carpeta del proyecto:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:DATABASE_URL='postgresql+psycopg://postgres:SU_CLAVE@localhost:5432/ventas_clase4'
python -m uvicorn app.main:app --reload
```

Sustituya `SU_CLAVE` por la contraseña real de PostgreSQL. Si contiene caracteres como `@`, `/`, `:` o `#`, utilice su codificación URL o cambie a una contraseña didáctica simple para una instancia local de prácticas. Mantenga la clave privada; no comparta capturas de la línea de conexión. `.env.example` es solo una plantilla, no se carga automáticamente. La variable se aplica solo a esa ventana de PowerShell.

Si PowerShell impide activar el entorno, ejecute `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` y `.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload`. En macOS/Linux active con `source .venv/bin/activate` y defina `export DATABASE_URL='postgresql+psycopg://postgres:SU_CLAVE@localhost:5432/ventas_clase4'`.

## Aplicación y consulta

Visite <http://127.0.0.1:8000/docs>. Cree Teclado (`50.00`) y Ratón (`20.00`), anote los ID devueltos y registre una venta de Teclado con cantidad 2. Consulte `GET /productos/{id}/ventas` y `GET /reportes/resumen`. El archivo `sql/consultas.sql` se puede abrir y ejecutar por bloques en **Query Tool de pgAdmin**, conectado a `ventas_clase4`; reemplace el ID 1 de ejemplo por el obtenido.

La aplicación crea las tablas e índice cuando inicia. `create_all` no actualiza esquemas existentes: en un proyecto real se gestionan migraciones. No reutilice la base de otros ejercicios.

## Prueba automatizada (base distinta)

La prueba de integración elimina y vuelve a crear `productos` y `ventas` en `ventas_clase4_test`. Cree esa base vacía en pgAdmin del mismo modo que la anterior; no coloque allí datos valiosos. En una nueva PowerShell, active el mismo entorno y ejecute:

```powershell
$env:TEST_DATABASE_URL='postgresql+psycopg://postgres:SU_CLAVE@localhost:5432/ventas_clase4_test'
python -m pytest -q
```

La prueba se omite si no define `TEST_DATABASE_URL`. El nombre de la base debe terminar en `_test`, requisito comprobado antes de borrar tablas. El cuaderno explica exactamente lo que se verifica.

## Solución rápida de fallos

| Síntoma | Comprobación |
|---|---|
| `connection refused` | Servicio PostgreSQL iniciado, host y puerto correctos, consulta pgAdmin satisfactoria. |
| `password authentication failed` | Contraseña del usuario `postgres` correcta y caracteres especiales codificados en la URL. |
| `database ... does not exist` | Cree `ventas_clase4` en pgAdmin y confirme en qué servidor está. |
| `No module named app` | Ejecute Uvicorn desde la raíz que contiene `app/`. |
| `ModuleNotFoundError: psycopg` | Active el entorno y ejecute `python -m pip install -r requirements.txt`. |
| `404` al registrar venta | Use un `producto_id` devuelto por `POST /productos`. |
| `409` al crear producto | Ese nombre ya existe en la base; use otro o consulte `GET /productos`. |
