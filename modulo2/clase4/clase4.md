Aquí tienes una versión organizada y clara de las notas, separando las instrucciones para **Linux (Fedora)** y **Windows** de manera estructurada:

---

### **1. Base de Datos en `psql`**
Ejecuta estos comandos en **psql** para crear y conectarte a la base de datos:

```sql
-- Crear la base de datos
CREATE DATABASE ventas_clase4;

-- Conectarse a la base de datos
\c ventas_clase4

-- Verificar la conexión
SELECT current_database(), current_user, version();
```

**Nota:** Si aparece un error de discordancia en `collation`, ejecuta:
```sql
ALTER DATABASE template1 REFRESH COLLATION VERSION;
```

---

### **2. Configuración del Entorno Virtual y Dependencias**

#### **Para Linux (Fedora)**
1. **Activar el entorno virtual** (si ya existe):
   ```bash
   source /home/julio/git/backend-python/.venv/bin/activate
   ```

2. **Navegar al directorio del proyecto**:
   ```bash
   cd /home/julio/git/backend-python/modulo2/clase4/Clase_04_Relaciones_Consultas_Avanzadas
   ```

3. **Instalar dependencias**:
   ```bash
   python -m pip install -r requirements.txt
   ```

4. **Si `pip` no funciona o falta**:
   ```bash
   deactivate
   rm -rf /home/julio/git/backend-python/.venv
   python3 -m venv /home/julio/git/backend-python/.venv
   source /home/julio/git/backend-python/.venv/bin/activate
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

---

#### **Para Windows**
1. **Crear y activar el entorno virtual**:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. **Instalar dependencias**:
   ```powershell
   python -m pip install -r requirements.txt
   ```

---

### **3. Variable de Entorno `DATABASE_URL`**

#### **Para Linux (Fedora)**
Exporta la variable en la terminal actual:
```bash
export DATABASE_URL='postgresql+psycopg://postgres:postgres@localhost:5432/ventas_clase4'
echo "$DATABASE_URL"
```

**Alternativa:** Crea un archivo `.env` en el directorio del proyecto con el siguiente contenido:
```env
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/ventas_clase4
```

---

#### **Para Windows**
Configura la variable en PowerShell:
```powershell
$env:DATABASE_URL="postgresql+psycopg://postgres:postgres@localhost:5432/ventas_clase4"
```

**Alternativa:** Crea un archivo `.env` en el directorio del proyecto con el siguiente contenido:
```env
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/ventas_clase4
```

---

### **4. Ejecutar la Aplicación**
Una vez configurado el entorno, ejecuta la aplicación con:
```bash
python -m uvicorn app.main:app --reload
```

---

### Resumen de Comandos por Sistema
| **Tarea**               | **Linux (Fedora)**                          | **Windows**                              |
|-------------------------|--------------------------------------------|------------------------------------------|
| **Activar entorno**     | `source .venv/bin/activate`               | `.\.venv\Scripts\Activate.ps1`          |
| **Instalar dependencias** | `pip install -r requirements.txt`         | `pip install -r requirements.txt`       |
| **Configurar `DATABASE_URL`** | `export DATABASE_URL=...` | `$env:DATABASE_URL="..."` |
| **Ejecutar app**        | `uvicorn app.main:app --reload`           | `uvicorn app.main:app --reload`         |

---
Estas notas están organizadas para facilitar la referencia según el sistema operativo que estés utilizando. ¿Necesitas ajustar algo más?