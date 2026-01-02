# Ejemplos de Uso - DBManager

## 1. Análisis Básico y Exportación Markdown

### Escenario: Documentar base de datos de e-commerce

```bash
# Conectar y analizar
dbmanager analyze \
  --host db.example.com \
  --user analyst \
  --database ecommerce_prod \
  --port 3306 \
  --output ./docs/ecommerce_schema.md

# Output: docs/ecommerce_schema.md (Markdown profesional)
```

**Documento generado contiene:**
- Resumen estadístico
- Esquema con todas las tablas
- Definición de cada columna (tipo, nullable, default)
- Claves primarias y foráneas
- Índices y constraints
- Relaciones entre tablas
- Vistas, procedimientos y funciones

---

## 2. Análisis de Dependencias

### Escenario: Entender impacto de cambios

```bash
# ¿Qué ocurre si eliminamos la tabla 'users'?
dbmanager dependencies \
  --database ecommerce_prod \
  --table users \
  --schema public

# Output:
# Impacto: HIGH
# 
# Tablas que referencian:
#   • public.orders
#   • public.reviews
#   • public.addresses
#   • public.wishlists
#
# Tablas referenciadas:
#   • public.roles (FK: user_role_id)
```

**Resultado:** Antes de eliminar `users`, debe considerar 4 tablas dependientes.

---

## 3. Detectar Referencias Circulares

### Escenario: Encontrar problemas estructurales

```bash
dbmanager circular --database ecommerce_prod

# Output:
# 🔄 Detección de Dependencias Circulares
#
# ⚠ Se encontraron 1 dependencias circulares:
#   • ecommerce.products ↔ ecommerce.inventory

# Causa potencial: 
# - products.default_inventory_id → inventory.id
# - inventory.product_id → products.id
```

**Recomendación:** Reestructurar para eliminar ciclos (problema de diseño).

---

## 4. Exportar a JSON para Herramientas Externas

### Escenario: Consumir metadata en otra aplicación

```bash
# Exportar modelo completo a JSON
dbmanager analyze \
  --database ecommerce_prod \
  --format json \
  --output ./schema.json

# Uso en Python:
import json

with open("schema.json") as f:
    db_model = json.load(f)

# Acceder a datos
tables = db_model["schemas"][0]["tables"]
for table in tables:
    print(f"Tabla: {table['name']}")
    for col in table["columns"]:
        print(f"  - {col['name']}: {col['type']}")
```

---

## 5. Uso Programático - Análisis Personalizado

### Escenario: Integración en pipeline de CI/CD

```python
# script_ci.py
from dbmanager.adapters.mysql import MySQLInspector
from dbmanager.services.analyzer import (
    DatabaseAnalyzer,
    DependencyDetector
)
from dbmanager.exporters.markdown import MarkdownExporter

# 1. Conectar e inspeccionar
inspector = MySQLInspector(
    host="localhost",
    user="ci_user",
    password="secure_pass",
    database="myapp_db"
)

# 2. Analizar
analyzer = DatabaseAnalyzer(inspector)
db_model = analyzer.analyze()

# 3. Detectar problemas
detector = DependencyDetector(db_model)
orphaned = detector.detect_orphaned_tables()
circular = detector.detect_circular_dependencies()

# 4. Reportar
if circular:
    print(f"ERROR: {len(circular)} referencias circulares detectadas")
    exit(1)

if orphaned:
    print(f"WARNING: {len(orphaned)} tablas huérfanas")

# 5. Exportar documentación
exporter = MarkdownExporter()
exporter.export(db_model, "./docs/schema.md")

print("✓ Análisis completado")
```

**Ejecución en GitHub Actions:**
```yaml
- name: Schema Analysis
  run: python script_ci.py

- name: Upload docs
  uses: actions/upload-artifact@v2
  with:
    name: database-docs
    path: docs/
```

---

## 6. Automatizar Documentación de Sprint

### Escenario: Documentar cambios de schema en cada release

```bash
#!/bin/bash
# scripts/generate_docs.sh

COMMIT_HASH=$(git rev-parse --short HEAD)
DB_HOST=${DB_HOST:-localhost}
DB_USER=${DB_USER:-root}
DB_NAME=${DB_NAME:-production}

echo "📊 Generating database documentation for commit $COMMIT_HASH..."

# Analizar base de datos
dbmanager analyze \
  --host $DB_HOST \
  --user $DB_USER \
  --database $DB_NAME \
  --output "docs/schema_${COMMIT_HASH}.md" \
  --include-definitions

# Generar también JSON para análisis automatizado
dbmanager analyze \
  --host $DB_HOST \
  --user $DB_USER \
  --database $DB_NAME \
  --format json \
  --output "docs/schema_${COMMIT_HASH}.json"

# Actualizar documento principal
cp "docs/schema_${COMMIT_HASH}.md" docs/CURRENT_SCHEMA.md

echo "✓ Documentation updated: docs/CURRENT_SCHEMA.md"
```

**Integración en CI:**
```yaml
- name: Generate docs on release
  if: startsWith(github.ref, 'refs/tags/')
  run: bash scripts/generate_docs.sh
  
- name: Commit docs
  run: |
    git add docs/
    git commit -m "docs: update schema documentation [skip ci]"
    git push
```

---

## 7. Análisis de Impacto antes de Refactoring

### Escenario: Planificar cambios de estructura

```python
# refactor_analysis.py
from dbmanager.adapters.mysql import MySQLInspector
from dbmanager.services.analyzer import (
    DatabaseAnalyzer,
    DependencyDetector
)

inspector = MySQLInspector(
    host="staging.db",
    user="admin",
    password="pass",
    database="myapp"
)

analyzer = DatabaseAnalyzer(inspector)
db = analyzer.analyze()
detector = DependencyDetector(db)

# Analizar cambios propuestos
changes = [
    ("users", "rename to accounts"),
    ("orders", "split into orders y order_items"),
    ("remove unused_table", "eliminar tabla huérfana"),
]

print("🔍 REFACTORING IMPACT ANALYSIS\n")

for change, description in changes:
    parts = change.split()
    table = parts[1] if len(parts) > 1 else parts[0]
    
    impact = detector.get_impact_analysis(table, "myapp")
    
    print(f"Change: {description}")
    print(f"Table: {table}")
    print(f"Impact Level: {impact['impact_level']}")
    print(f"  Affected tables: {len(impact['tables_that_reference'])}")
    print(f"  Dependencies: {len(impact['tables_referenced'])}")
    print()
```

---

## 8. Validar Convenciones de Nombres

### Escenario: Asegurar consistencia de estructura

```python
# validate_naming.py
from dbmanager.adapters.mysql import MySQLInspector
from dbmanager.services.analyzer import DatabaseAnalyzer
from dbmanager.core.domain import Database

# Reglas de convención
CONVENTIONS = {
    'table_suffix': 's',  # users, products, orders
    'pk_pattern': 'id',
    'fk_pattern': '{table}_id',  # user_id, product_id
    'index_prefix': 'idx_',
}

inspector = MySQLInspector(...)
db = analyzer.analyze()

violations = []

for table in db.all_tables():
    # Validar nombre tabla
    if not table.name.endswith(CONVENTIONS['table_suffix']):
        violations.append({
            'table': table.name,
            'rule': 'table_suffix',
            'expected': f'ends with "{CONVENTIONS["table_suffix"]}"',
            'severity': 'WARNING'
        })
    
    # Validar primary key
    if table.primary_key:
        if table.primary_key.columns[0] != CONVENTIONS['pk_pattern']:
            violations.append({
                'table': table.name,
                'rule': 'pk_pattern',
                'expected': CONVENTIONS['pk_pattern'],
                'actual': table.primary_key.columns[0],
                'severity': 'INFO'
            })

# Reportar
if violations:
    print(f"\n❌ {len(violations)} convention violations found:\n")
    for v in violations:
        print(f"  [{v['severity']}] {v['table']}: {v['rule']}")
        print(f"         Expected: {v.get('expected', 'N/A')}")
        if 'actual' in v:
            print(f"         Actual: {v['actual']}")
else:
    print("\n✅ All conventions validated!")
```

---

## 9. Documentación Multi-Formato

### Escenario: Proporcionar documentación a múltiples audiencias

```bash
#!/bin/bash
# scripts/export_all_formats.sh

DB_NAME="ecommerce_prod"

echo "Exporting database documentation in all formats..."

# Markdown para desarrolladores (detallado)
dbmanager analyze \
  --database $DB_NAME \
  --format markdown \
  --output docs/DATABASE.md \
  --include-definitions

# JSON para herramientas (estructurado)
dbmanager analyze \
  --database $DB_NAME \
  --format json \
  --output docs/schema.json

# HTML para presentaciones (visual)
# (futuro - próxima versión)
# dbmanager analyze \
#   --database $DB_NAME \
#   --format html \
#   --theme default \
#   --output docs/schema.html

echo "✓ Documentation exported:"
echo "  - docs/DATABASE.md (para desarrolladores)"
echo "  - docs/schema.json (para herramientas)"
```

---

## 10. Integración en Wiki/Confluence

### Escenario: Mantener documentación sincronizada

```python
# sync_to_confluence.py
import json
import requests
from dbmanager.adapters.mysql import MySQLInspector
from dbmanager.services.analyzer import DatabaseAnalyzer
from dbmanager.exporters.markdown import MarkdownExporter

# 1. Analizar BD
inspector = MySQLInspector(...)
db = DatabaseAnalyzer(inspector).analyze()

# 2. Exportar Markdown
exporter = MarkdownExporter()
exporter.export(db, "schema.md")

# 3. Subir a Confluence
with open("schema.md") as f:
    content = f.read()

# Convertir Markdown → Confluence format
confluence_content = markdown_to_confluence(content)

# API call a Confluence
response = requests.put(
    f"https://confluence.example.com/rest/api/content/{PAGE_ID}",
    headers={
        "Authorization": f"Bearer {CONFLUENCE_TOKEN}",
        "Content-Type": "application/json"
    },
    json={
        "version": {"number": version + 1},
        "title": "Database Schema Documentation",
        "body": {
            "storage": {
                "value": confluence_content,
                "representation": "storage"
            }
        }
    }
)

if response.status_code == 200:
    print("✓ Confluence documentation updated")
else:
    print(f"✗ Error updating Confluence: {response.status_code}")
```

---

## Tips y Mejores Prácticas

1. **Usa variables de entorno para credenciales**
   ```bash
   export DB_HOST=localhost
   export DB_USER=analyst
   export DB_PASS=$(aws secretsmanager get-secret-value --secret-id db-pass --query 'SecretString' --output text)
   dbmanager analyze --database mydb
   ```

2. **Ejecuta análisis regularmente (diariamente en CI)**
   - Detecta cambios inesperados
   - Mantiene documentación fresca
   - Identifica problemas de estructura

3. **Versiona la documentación JSON**
   - Permite diff automatizado
   - Detecta cambios de schema
   - Facilita auditoría

4. **Combina con herramientas de análisis**
   - Envía output a data lakes
   - Integra con BI tools
   - Genera alertas de cambios

5. **Documentación como código**
   - Commitea schema.md en repo
   - Revísalo en PRs
   - Actualízalo en cada release

---

¡Estos ejemplos demuestran que DBManager es una herramienta flexible, poderosa y lista para producción!
