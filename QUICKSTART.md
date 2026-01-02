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
   • Markdown: output/topadministrativo.md
   • JSON:     output/topadministrativo.json
```

---

## 📖 Entender la Documentación Generada

### Markdown (`output/nombre_bd.md`)

```markdown
# Database Documentation: topadministrativo

## Tablas (107)

### usuarios
- **Columnas:** 12
- **Clave primaria:** id
- **Claves foráneas:** 3
- **Índices:** 5

#### Columnas
| Nombre | Tipo | Nullable | Clave |
|--------|------|----------|-------|
| id | BIGINT | NO | PRIMARY |
| email | VARCHAR(255) | NO | - |
| ...
```

### JSON (`output/nombre_bd.json`)

```json
{
  "name": "topadministrativo",
  "motor": "MySQL",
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
   - Lee [README.md](README.md) para arquitectura completa
   - Revisa `dbmanager/core/domain/entities.py` para entidades

3. **Integrar en tu flujo**
   - Versionar los archivos `.md` y `.json` en Git
   - Actualiza la documentación con cada cambio de schema
   - Usa JSON para automatización (parsing, validación)

4. **Contribuir**
   - Ver [README.md#Contribuir](README.md#🤝-contribuir)
   - Agregar nuevos exporters o motores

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

- 📖 [README.md](README.md) - Documentación completa
- 🏗️ [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) - Detalles arquitectura
- 💻 [GitHub Issues](https://github.com/yourusername/dbmanager/issues) - Reportar bugs
- 💬 [Discussions](https://github.com/yourusername/dbmanager/discussions) - Preguntas

---

**¡Listo! Ya tienes documentación automática de tu BD** 🚀
````
dbmanager analyze --database mydb --output ./docs/schema.md

# Exportar a JSON
dbmanager analyze --database mydb --format json --output ./schema.json

# Analizar dependencias de tabla
dbmanager dependencies --database mydb --table users

# Detectar referencias circulares
dbmanager circular --database mydb

# Probar conexión
dbmanager test --database mydb

# Ver versión
dbmanager version
```

## Uso Programático

```python
from dbmanager.adapters.mysql import MySQLInspector
from dbmanager.services.analyzer import DatabaseAnalyzer
from dbmanager.exporters.markdown import MarkdownExporter

# 1. Inspeccionar
inspector = MySQLInspector(
    host="localhost",
    user="root",
    password="password",
    database="mydb"
)

# 2. Analizar
analyzer = DatabaseAnalyzer(inspector)
database = analyzer.analyze()

# 3. Exportar
exporter = MarkdownExporter()
exporter.export(database, "schema.md")

print(f"✓ Analizado: {database.table_count} tablas")
```

## Arquitectura en 30 Segundos

```
Core Domain          Adapters              Services             Exporters
-----------          --------              --------             ---------
Database             MySQLInspector        DatabaseAnalyzer     MarkdownExporter
Schema      ────→    (introspección)  ────→  RelationshipBuilder  JSONExporter
Table                                        DependencyDetector   HTMLExporter
Column
Relation
```

## Siguientes Pasos

1. **Documentación completa**: Ver [README.md](README.md)
2. **Arquitectura detallada**: Ver [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
3. **Guía de extensión**: Ver [docs/EXTENSION.md](docs/EXTENSION.md)
4. **Ejemplos prácticos**: Ver [docs/EXAMPLES.md](docs/EXAMPLES.md)
5. **Tests**: `pytest tests/ -v`

## Troubleshooting

**"Connection refused"**
```bash
# Verificar que MySQL está corriendo
dbmanager test --database mydb

# Ajustar parámetros de conexión
dbmanager analyze \
  --host 192.168.1.100 \
  --port 3307 \
  --database mydb
```

**"Access denied"**
```bash
# Verificar credenciales
mysql -u root -p -h localhost

# Usuario necesita permisos sobre INFORMATION_SCHEMA (read-only)
GRANT SELECT ON information_schema.* TO 'analyst'@'localhost';
```

**"Module not found"**
```bash
# Reinstalar en modo desarrollo
pip install -e ".[dev]"

# Verificar instalación
python -c "from dbmanager.core.domain import Database; print('OK')"
```

## Recursos

- 📖 [README.md](../README.md) - Información general
- 🏗️ [docs/ARCHITECTURE.md](../docs/ARCHITECTURE.md) - Decisiones técnicas
- 🔧 [docs/EXTENSION.md](../docs/EXTENSION.md) - Extensibilidad
- 📚 [docs/EXAMPLES.md](../docs/EXAMPLES.md) - Casos de uso
- 💻 [dbmanager/cli/main.py](../dbmanager/cli/main.py) - CLI code

---

**¡Felicidades! Ya tienes DBManager funcionando. 🚀**
