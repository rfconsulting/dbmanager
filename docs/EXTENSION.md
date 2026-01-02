# Guía de Extensión - Agregar Nuevos Componentes

## 1. Agregar Soporte para Nuevo Motor de Base de Datos

### Caso de uso: Agregar PostgreSQL

#### Paso 1: Crear adaptador

```bash
mkdir -p dbmanager/adapters/postgresql
touch dbmanager/adapters/postgresql/__init__.py
```

#### Paso 2: Implementar inspectores

`dbmanager/adapters/postgresql/__init__.py`:

```python
from typing import List, Optional
import psycopg2

from dbmanager.core.domain import Database, Schema, Table, Column, ColumnType
from dbmanager.core.exceptions import ConnectionException, InspectionException
from dbmanager.adapters.base import DatabaseInspector


class PostgreSQLInspector(DatabaseInspector):
    """Inspector para PostgreSQL 10+."""

    def __init__(
        self,
        host: str,
        user: str,
        password: str,
        database: str,
        port: int = 5432,
    ):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port
        self.connection = None

    def connect(self) -> None:
        """Conecta a PostgreSQL."""
        try:
            self.connection = psycopg2.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port,
            )
        except Exception as e:
            raise ConnectionException(
                f"No se pudo conectar a PostgreSQL: {str(e)}"
            ) from e

    def disconnect(self) -> None:
        """Desconecta."""
        if self.connection:
            self.connection.close()

    def test_connection(self) -> bool:
        """Verifica conexión."""
        try:
            if not self.connection:
                self.connect()
            cursor = self.connection.cursor()
            cursor.execute("SELECT 1")
            cursor.close()
            return True
        except Exception:
            return False

    def inspect(self) -> Database:
        """Inspecciona PostgreSQL."""
        if not self.test_connection():
            raise ConnectionException("No hay conexión")

        # Implementar similar a MySQLInspector pero usando:
        # - information_schema.tables
        # - information_schema.columns
        # - table_constraints
        # - etc

        # Retornar Database completo
        pass

    def get_motor_name(self) -> str:
        return "PostgreSQL"

    def get_motor_version(self) -> str:
        cursor = self.connection.cursor()
        cursor.execute("SELECT version()")
        version = cursor.fetchone()[0]
        cursor.close()
        return version

    @staticmethod
    def _map_column_type(pg_type: str) -> ColumnType:
        """Mapea tipo PostgreSQL al neutro."""
        pg_type_lower = pg_type.lower()

        if pg_type_lower in ["integer", "int4"]:
            return ColumnType.INTEGER
        if pg_type_lower in ["bigint", "int8"]:
            return ColumnType.BIGINT
        if pg_type_lower.startswith("numeric"):
            return ColumnType.DECIMAL
        if pg_type_lower in ["character varying", "varchar"]:
            return ColumnType.VARCHAR
        if pg_type_lower == "text":
            return ColumnType.TEXT
        if pg_type_lower == "timestamp":
            return ColumnType.DATETIME
        if pg_type_lower == "date":
            return ColumnType.DATE
        if pg_type_lower == "json":
            return ColumnType.JSON
        if pg_type_lower == "boolean":
            return ColumnType.BOOLEAN

        return ColumnType.UNKNOWN
```

#### Paso 3: Usar en CLI

`dbmanager/cli/main.py`:

```python
from dbmanager.adapters.postgresql import PostgreSQLInspector

@app.command()
def analyze(
    # ... opciones existentes ...
    motor: str = typer.Option(
        "mysql",
        help="Motor: mysql, postgresql"
    ),
):
    """Analiza base de datos."""
    if motor == "mysql":
        inspector = MySQLInspector(host=host, user=user, ...)
    elif motor == "postgresql":
        inspector = PostgreSQLInspector(host=host, user=user, ...)
    else:
        raise DBManagerException(f"Motor no soportado: {motor}")

    analyzer = DatabaseAnalyzer(inspector)
    db_model = analyzer.analyze()
    # ...
```

---

## 2. Agregar Nuevo Formato de Exportación

### Caso de uso: HTML Exporter con Jinja2

#### Paso 1: Crear exporter

`dbmanager/exporters/html.py`:

```python
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

from dbmanager.core.domain import Database
from dbmanager.core.exceptions import ExportException
from .base import DocumentExporter


class HTMLExporter(DocumentExporter):
    """Exporta a HTML interactivo."""

    def __init__(self, theme: str = "default"):
        """
        Args:
            theme: Tema (default, dark, minimal)
        """
        self.theme = theme

    def export(self, database: Database, output_path: str) -> None:
        """Exporta a HTML."""
        try:
            output = Path(output_path)
            output.parent.mkdir(parents=True, exist_ok=True)

            # Cargar templates
            template_dir = Path(__file__).parent / "templates"
            env = Environment(
                loader=FileSystemLoader(template_dir),
                autoescape=True,
            )

            template = env.get_template(f"{self.theme}.html")

            # Renderizar
            html_content = template.render(database=database)

            with open(output, "w", encoding="utf-8") as f:
                f.write(html_content)

        except Exception as e:
            raise ExportException(
                f"Error exportando a HTML: {str(e)}"
            ) from e

    def get_format_name(self) -> str:
        return "HTML"
```

#### Paso 2: Crear templates

`dbmanager/exporters/templates/default.html`:

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Documentación: {{ database.name }}</title>
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, sans-serif; }
        h1 { color: #333; }
        table { border-collapse: collapse; width: 100%; }
        th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
        th { background-color: #f8f9fa; }
    </style>
</head>
<body>
    <h1>Documentación: {{ database.name }}</h1>
    
    <p><strong>Motor:</strong> {{ database.motor }}</p>
    <p><strong>Tablas:</strong> {{ database.table_count }}</p>
    
    {% for schema in database.schemas %}
        <h2>{{ schema.name }}</h2>
        
        {% for table in schema.tables %}
            <h3>Tabla: {{ table.name }}</h3>
            <table>
                <thead>
                    <tr>
                        <th>Columna</th>
                        <th>Tipo</th>
                        <th>Nullable</th>
                    </tr>
                </thead>
                <tbody>
                    {% for column in table.columns %}
                        <tr>
                            <td>{{ column.name }}</td>
                            <td>{{ column.original_type }}</td>
                            <td>{{ column.nullable }}</td>
                        </tr>
                    {% endfor %}
                </tbody>
            </table>
        {% endfor %}
    {% endfor %}
</body>
</html>
```

#### Paso 3: Registrar en CLI

`dbmanager/cli/main.py`:

```python
from dbmanager.exporters.html import HTMLExporter

@app.command()
def analyze(
    # ...
    format: str = typer.Option(
        "markdown",
        help="Formato: markdown, json, html"
    ),
    # ...
):
    if format == "html":
        exporter = HTMLExporter(theme="default")
    # ...
```

---

## 3. Agregar Nuevo Analizador

### Caso de uso: Detectar columnas no indexadas

#### Paso 1: Extensión de DependencyDetector

`dbmanager/services/analyzer.py`:

```python
class PerformanceAnalyzer:
    """Detecta problemas de performance potenciales."""

    def __init__(self, database: Database):
        self.database = database

    def detect_unindexed_foreign_keys(self) -> List[Dict]:
        """Columnas FK sin índice (problema de performance)."""
        issues = []

        for table in self.database.all_tables():
            for fk in table.foreign_keys:
                # Verificar si FK está indexada
                indexed = any(
                    fk.local_columns[0] in idx.columns
                    for idx in table.indexes
                )

                if not indexed:
                    issues.append({
                        "table": table.fully_qualified_name,
                        "foreign_key": fk.name,
                        "columns": fk.local_columns,
                        "severity": "WARNING",
                    })

        return issues

    def detect_missing_primary_keys(self) -> List[str]:
        """Tablas sin clave primaria."""
        missing = []

        for table in self.database.all_tables():
            if not table.primary_key:
                missing.append(table.fully_qualified_name)

        return missing
```

#### Paso 2: Usar en CLI

```python
@app.command()
def analyze_performance(
    # ... opciones de conexión ...
):
    """Detecta problemas de performance."""
    analyzer = DatabaseAnalyzer(inspector)
    db_model = analyzer.analyze()

    perf = PerformanceAnalyzer(db_model)

    unindexed_fks = perf.detect_unindexed_foreign_keys()
    if unindexed_fks:
        console.print("[yellow]⚠ Claves foráneas sin índice:[/yellow]")
        for issue in unindexed_fks:
            console.print(f"  • {issue['table']}.{issue['columns']}")
```

---

## 4. Agregar Validación de Reglas

### Caso de uso: Validar convenciones de nombrado

#### Paso 1: Crear validador

`dbmanager/services/validators.py`:

```python
from typing import List, Dict
from enum import Enum

class ValidationSeverity(Enum):
    ERROR = "ERROR"
    WARNING = "WARNING"
    INFO = "INFO"


class NamingValidator:
    """Valida convenciones de nombres."""

    def __init__(self, database: Database, conventions: Dict):
        """
        Args:
            conventions: {
                'table_prefix': '',
                'table_suffix': 's',
                'pk_pattern': 'id',
                'fk_pattern': '{table}_id',
            }
        """
        self.database = database
        self.conventions = conventions

    def validate(self) -> List[Dict]:
        """Retorna lista de violaciones."""
        issues = []

        for table in self.database.all_tables():
            # Validar nombre tabla
            if not table.name.endswith(self.conventions.get('table_suffix', 's')):
                issues.append({
                    "entity": table.fully_qualified_name,
                    "type": "table_naming",
                    "severity": ValidationSeverity.WARNING,
                    "message": f"Tabla no termina en 's'",
                })

            # Validar PK
            if table.primary_key:
                expected_pk = self.conventions.get('pk_pattern', 'id')
                if table.primary_key.columns[0] != expected_pk:
                    issues.append({
                        "entity": table.fully_qualified_name,
                        "type": "pk_naming",
                        "severity": ValidationSeverity.INFO,
                        "message": f"PK es '{table.primary_key.columns[0]}', "
                                   f"se espera '{expected_pk}'",
                    })

        return issues
```

#### Paso 2: CLI para validación

```python
@app.command()
def validate(
    # ... opciones de conexión ...
    conventions_file: Optional[str] = typer.Option(
        None,
        help="JSON con convenciones (tabla_suffix, pk_pattern, etc)"
    ),
):
    """Valida convenciones de base de datos."""
    # Cargar convenciones desde JSON
    conventions = json.load(open(conventions_file))

    analyzer = DatabaseAnalyzer(inspector)
    db_model = analyzer.analyze()

    validator = NamingValidator(db_model, conventions)
    issues = validator.validate()

    if issues:
        console.print(f"[yellow]Encontradas {len(issues)} violaciones:[/yellow]\n")
        for issue in issues:
            console.print(
                f"  [{issue['severity'].value}] {issue['entity']}: "
                f"{issue['message']}"
            )
    else:
        console.print("[green]✓ Todas las convenciones cumplidas[/green]")
```

---

## Testing Nuevos Componentes

```python
# tests/unit/test_postgresql_adapter.py
from dbmanager.adapters.postgresql import PostgreSQLInspector

def test_postgresql_column_type_mapping():
    assert PostgreSQLInspector._map_column_type("integer") == ColumnType.INTEGER
    assert PostgreSQLInspector._map_column_type("varchar") == ColumnType.VARCHAR
    assert PostgreSQLInspector._map_column_type("unknown_type") == ColumnType.UNKNOWN


# tests/integration/test_postgresql_inspector.py
@pytest.fixture
def postgresql_connection():
    """Conecta a BD PostgreSQL de prueba."""
    conn = psycopg2.connect(os.getenv("TEST_PG_CONNECTION_STRING"))
    yield conn
    conn.close()

def test_inspector_extracts_tables(postgresql_connection):
    inspector = PostgreSQLInspector(...)
    db = inspector.inspect()
    assert db.table_count > 0
```

---

## Checklist para Nueva Característica

- [ ] Crear archivo en carpeta apropiada (`adapters/`, `services/`, `exporters/`)
- [ ] Implementar interfaz requerida (`DatabaseInspector`, `DocumentExporter`, etc)
- [ ] Agregar docstrings a clases y métodos
- [ ] Agregar tipos con `typing`
- [ ] Crear tests unitarios en `tests/unit/`
- [ ] Crear tests integración en `tests/integration/`
- [ ] Actualizar CLI en `cli/main.py` si es necesario
- [ ] Actualizar README.md
- [ ] Ejecutar `pytest` y verificar cobertura
- [ ] Ejecutar `mypy` y verificar tipos
- [ ] Ejecutar `black` para format

```bash
# Checklist automático
pytest --cov=dbmanager
mypy dbmanager/ --strict
black dbmanager/
flake8 dbmanager/
```

---

## Patrón: Inspector → Service → Exporter

```
┌─────────────────────┐
│ DatabaseInspector   │  (Extrae datos crudos)
│ (MySQL, PostgreSQL) │
└──────────┬──────────┘
           │
           ↓
┌─────────────────────┐
│ DatabaseAnalyzer    │  (Enriquece con análisis)
│ RelationshipBuilder  │
│ DependencyDetector   │
└──────────┬──────────┘
           │
           ↓
┌─────────────────────┐
│ DocumentExporter    │  (Formatea salida)
│ (Markdown, JSON,    │
│  HTML, PDF...)      │
└─────────────────────┘
```

Cada componente es:
- **Independiente**: Puede usarse sin otros
- **Testeable**: Unit tests sin dependencias
- **Extensible**: Agregar nuevos sin modificar existentes

¡Feliz desarrollo!
