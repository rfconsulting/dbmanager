# Quick Start - DBManager en 5 Minutos

## ⚡ Inicio Rápido

### 1. Clonar y configurar (2 minutos)

**Windows:**
```powershell
git clone https://github.com/yourusername/dbmanager.git
cd dbmanager
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

**Linux/Mac:**
```bash
git clone https://github.com/yourusername/dbmanager.git
cd dbmanager
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configurar credenciales (1 minuto)

Edita el archivo `.env` en la raíz:

```env
MYSQL_HOST=192.168.99.5
MYSQL_PORT=3307
MYSQL_USER=root
MYSQL_PASSWORD=tu_contraseña_aqui
MYSQL_DATABASE=nombre_de_tu_base_datos
```

### 3. Generar documentación (2 minutos)

**Windows:**
```powershell
python run_analysis.py
```

**Linux/Mac:**
```bash
python run_analysis.py
```

**Salida esperada:**
```
🔍 Generando documentación (Markdown + JSON)...
   Host: 192.168.99.5:3307
   Usuario: root
   Base de datos: topadministrativo

📝 Generando Markdown...
✓ Análisis completado exitosamente!

📊 Generando JSON...
✓ Análisis completado exitosamente!

📄 Archivos generados:
   • Markdown: output/topadministrativo.md  (150 KB)
   • JSON:     output/topadministrativo.json (993 KB)
```

---

## 📖 Entender la Documentación Generada

### Markdown (`output/nombre_bd.md`)

```markdown
# Documentación de Base de Datos: `topadministrativo`

**Motor:** MariaDB 10.9.8-MariaDB
**Tablas:** 107
**Funciones:** 1

## Tabla: usuarios

| Columna | Tipo | Nullable | Clave |
|---------|------|----------|-------|
| id | BIGINT | NO | PRIMARY |
| email | VARCHAR(255) | NO | UNIQUE |
| created_at | DATETIME | YES | - |
```

### JSON (`output/nombre_bd.json`)

```json
{
  "name": "topadministrativo",
  "motor": "MariaDB",
  "version": "10.9.8",
  "schemas": [
    {
      "name": "topadministrativo",
      "tables": [
        {
          "name": "usuarios",
          "columns": [...]
        }
      ]
    }
  ]
}
```

---

## 🎯 Casos de Uso

### Caso 1: Documentar una BD existente
```powershell
python run_analysis.py
# Genera: output/*.md y output/*.json
```

### Caso 2: Analizar una BD diferente
Edita `.env`:
```env
MYSQL_DATABASE=otra_base_datos
```

Luego ejecuta:
```powershell
python run_analysis.py
```

### Caso 3: Usar CLI directo (sin .env)
```powershell
python -m dbmanager.cli.main analyze `
  --host localhost `
  --user root `
  --password secreto `
  --database mydb `
  --format markdown `
  --output ./docs/mydb.md
```

---

## 🐛 Troubleshooting

### ❌ "Can't connect to MySQL"

Verifica:
```powershell
# 1. MySQL está corriendo
Get-Process mysqld

# 2. Credenciales en .env son correctas
cat .env

# 3. Host/puerto accesibles
Test-NetConnection -ComputerName 192.168.99.5 -Port 3307
```

### ❌ "Access denied for user"

```powershell
# Verifica usuario y contraseña en .env
cat .env | Select-String "PASSWORD|USER"
```

### ❌ "Database 'xxx' doesn't exist"

```powershell
# Verifica que existe la BD
# En MySQL:
# SHOW DATABASES;
```

### ❌ "ModuleNotFoundError: No module named..."

```powershell
# Asegúrate de estar en el venv
.venv\Scripts\activate

# Reinstala dependencias
pip install -r requirements.txt
```

---

## 📚 Próximos Pasos

1. **Explora la documentación generada**
   - Abre `output/nombre_bd.md` en VS Code
   - Revisa estructura de tablas y relaciones

2. **Entender la arquitectura**
   - Lee [README.md](../README.md) para arquitectura completa
   - Revisa `dbmanager/core/domain/entities.py` para entidades

3. **Integrar en tu flujo**
   - Versiona los archivos `.md` y `.json` en Git
   - Actualiza la documentación con cada cambio de schema
   - Usa JSON para automatización (parsing, validación)

4. **Ver el roadmap**
   - [docs/UPGRADE_PLAN.md](UPGRADE_PLAN.md) - Fases 1-5 para v0.2.0

---

## 💡 Tips Profesionales

### Actualizar documentación automáticamente

Crea un script que genere documentación después de migrations:

```powershell
# after_migration.ps1
.venv\Scripts\python run_analysis.py
git add output/
git commit -m "docs: update database documentation"
```

### Exportar JSON para automatización

El JSON exportado es estructurado:

```python
import json

with open('output/database.json', 'r') as f:
    db = json.load(f)
    
# Iterar tablas
for schema in db['schemas']:
    for table in schema['tables']:
        print(f"Tabla: {table['name']}")
        for col in table['columns']:
            print(f"  - {col['name']}: {col['column_type']}")
```

### Comparar schemas entre ambientes

```bash
# Dev
MYSQL_DATABASE=dev_db python run_analysis.py

# Prod
MYSQL_DATABASE=prod_db python run_analysis.py

# Comparar JSON
diff output/dev_db.json output/prod_db.json
```

---

## 🆘 Necesitas Ayuda?

- 📖 [README.md](../README.md) - Documentación completa
- 🏗️ [docs/INDEX.md](INDEX.md) - Índice centralizado
- 💻 [docs/ARCHITECTURE.md](ARCHITECTURE.md) - Detalles técnicos
- 💬 [GitHub Issues](https://github.com/yourusername/dbmanager/issues) - Reportar bugs
- 💬 [Discussions](https://github.com/yourusername/dbmanager/discussions) - Preguntas

---

**¡Listo! Ya tienes documentación automática de tu BD** 🚀
