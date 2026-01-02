# Arquitectura DBManager - Decisiones Técnicas Justificadas

## Principios Rectores

1. **Clean Architecture**: Independencia de frameworks externos en el dominio
2. **SOLID**: DIP (Dependency Inversion), SRP (Single Responsibility), OCP (Open/Closed)
3. **Domain-Driven Design**: Lenguaje ubicuo centrado en metadatos de BD
4. **Motor-Agnostic**: Core no conoce MySQL, SQL Server, PostgreSQL
5. **Read-only**: Nunca modifica, siempre introspecciona

## Flujo de Datos

```
MySQL Database
    ↓
[MySQLInspector - INFORMACIÓN_SCHEMA]
    ↓ (queries SQL)
Raw Metadata (dict/tuples)
    ↓
[Mapeo a Entidades - entities.py]
    ↓
Database Model (agnóstico)
    ↓
[DatabaseAnalyzer]
    ↓ (construye relaciones, detecta patrones)
Analyzed Database Model
    ↓
[MarkdownExporter | JSONExporter | ...]
    ↓
output.md / output.json
```

## Decisión 1: Dataclasses vs Pydantic

### Escogido: Dataclasses

**Por qué:**
- Serialización automática a dict/JSON con `dataclasses.asdict()`
- Tipado completo sin overhead
- Cero dependencias en el dominio
- `frozen=True` puede usarse para inmutabilidad

**Pydantic sería overkill porque:**
- No necesitamos validación compleja (datos vienen de BD confiable)
- Serialización/deserialización automática es más simple
- Menor footprint de memoria

**Código:**
```python
@dataclass
class Table:
    name: str
    schema: str
    columns: List[Column] = field(default_factory=list)
```

---

## Decisión 2: Interfaz DatabaseInspector vs Herencia

### Escogido: ABC (Abstract Base Class)

**Por qué:**
- Duck typing con contrato explícito
- Fuerza implementadores a cumplir interfaz
- Mypy lo valida en tiempo de desarrollo
- Patrones de inyección de dependencias limpios

**Ejemplo:**
```python
class DatabaseInspector(ABC):
    @abstractmethod
    def inspect(self) -> Database:
        pass

class MySQLInspector(DatabaseInspector):
    def inspect(self) -> Database:
        # implementación
        pass
```

**Beneficio para extensión:**
Agregar PostgreSQL es solo crear `PostgreSQLInspector` sin tocar código existente (OCP).

---

## Decisión 3: Conexión en Inspector vs Factory

### Escogido: Responsabilidad en Inspector

MySQLInspector maneja su propia conexión:

```python
def __init__(self, host, user, password, database, port=3306):
    self.host = host
    self.connection = None

def connect(self):
    self.connection = mysql.connector.connect(...)
```

**Por qué NO un Factory:**
- Prematura abstracción (tenemos solo MySQL)
- Complejidad innecesaria en MVP
- Inspector ya es una factory conceptual

**Cuando escalar:**
```python
# Futura v0.2
inspector = InspectorFactory.create(
    motor="postgresql",
    config={...}
)
```

---

## Decisión 4: Información_Schema vs Reflection/Introspection ORM

### Escogido: INFORMATION_SCHEMA SQL directo

**Queries MySQL:**
```sql
SELECT * FROM INFORMATION_SCHEMA.TABLES
SELECT * FROM INFORMATION_SCHEMA.COLUMNS
SELECT * FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE
```

**Beneficios:**
- Control total sobre qué datos extraemos
- Sin dependencia de SQLAlchemy
- Explícito y testeable
- MySQL nativo = máxima velocidad

**Tradeoff:**
- Código SQL más verbose
- Pero comentado y bien estructurado

---

## Decisión 5: Relaciones Construidas vs Calculadas en Tiempo Real

### Escogido: Construidas durante análisis

`DatabaseAnalyzer.analyze()` ejecuta:
```python
database = inspector.inspect()  # Extrae tablas, columnas, FKs
self._build_relations(database)  # Construye grafo
```

**Beneficios:**
- Relaciones disponibles para todos los exporters sin recalcular
- Performance: O(1) en búsquedas vs O(n) cada vez
- Análisis de dependencias más rápido

---

## Decisión 6: Markdown vs Template Engines (Jinja2)

### Escogido: String building directo (MVP)

MarkdownExporter genera Markdown con f-strings y concatenación:

```python
def _generate_table_section(self, schema, table):
    md = f"#### Tabla: `{table.name}`\n"
    md += self._generate_columns_table(table)
    return md
```

**Razón:**
- MVP: Mantenibilidad > Flexibilidad
- Sin dependencias externas
- Lógica clara y testeable

**Para v0.3:**
Migrar a Jinja2 cuando necesitemos:
- Múltiples temas/formatos Markdown
- Personalización del usuario
- Reutilización de bloques

---

## Decisión 7: Logging vs Print/Rich

### Escogido: Rich para CLI, sin logging en dominio

**Rich en CLI (`cli/main.py`):**
```python
console.print(f"[green]✓[/green] Análisis completado")
```

**Dominio sin logging:**
- Dominio es agnóstico a IO
- Excepciones comunican estados de error
- CLI decide cómo mostrar

**Beneficio:**
- Testeabilidad: No hay IO side effects
- Reutilización: Otros CLIs usan mismos servicios

---

## Decisión 8: Análisis Síncrono vs Async

### Escogido: Síncrono (MVP)

```python
def analyze(self) -> Database:  # No async
    database = self.inspector.inspect()
    self._build_relations(database)
    return database
```

**Razón:**
- Consultas SQL son rápidas (<5s para la mayoría de BDs)
- Simplicidad: Menos código, menos bugs
- Soporte universal (CLI, tests, notebooks)

**Para v0.4:**
```python
async def analyze_async(self) -> Database:
    database = await self.inspector.inspect_async()
```

---

## Decisión 9: Caché vs Fresh Analysis

### Escogido: Fresh analysis (MVP)

Cada `dbmanager analyze` consulta INFORMATION_SCHEMA desde cero.

**Futuro (v0.2):**
```python
@cache(ttl=3600)  # Caché 1 hora
def analyze(self, database):
    return self.inspector.inspect()
```

**Razón actual:**
- Structures change: No sabes cuándo cambió el schema
- Espacio extra de caché no vale vs IO de BD

---

## Decisión 10: Exporters Acoplados vs Con Templates

### Escogido: Exporters con lógica propia (MVP)

Cada exporter maneja su formato:
- `MarkdownExporter`: Sabe cómo hacer Markdown
- `JSONExporter`: Sabe cómo serializar a JSON
- HTML (futuro): Sabe cómo hacer HTML

**No templates separadas porque:**
- JSON tiene estructura fija (no necesita templates)
- Markdown inicial es simple (sin temas)

**Para v0.3 (HTML con múltiples temas):**
```
exporters/
  └── templates/
      ├── default.html
      ├── dark.html
      └── minimal.html
```

---

## Decisión 11: Tipo Enum vs String para ColumnType

### Escogido: Enum `ColumnType`

```python
class ColumnType(Enum):
    INTEGER = "INTEGER"
    VARCHAR = "VARCHAR"
    DATETIME = "DATETIME"
    UNKNOWN = "UNKNOWN"
```

**Beneficios:**
- Type safety: Mypy valida
- Exhaustiveness checking (en match statements)
- Mapping MySQL → Neutral explícito

```python
@staticmethod
def _map_column_type(mysql_type: str) -> ColumnType:
    if mysql_type_lower.startswith("varchar"):
        return ColumnType.VARCHAR
    return ColumnType.UNKNOWN
```

---

## Decisión 12: Manejo de Errores: Excepciones vs Logging

### Escogido: Excepciones específicas

```python
class InspectionException(DBManagerException):
    """Error durante introspección"""
    pass

raise InspectionException(f"No se pudo conectar: {str(e)}")
```

**Jerarquía:**
```
DBManagerException (base)
├── ConnectionException
├── InspectionException
├── ValidationException
├── ExportException
└── MotorNotSupportedException
```

**Beneficio:**
- CLI captura específico: `except ConnectionException`
- Tests verifican excepciones: `pytest.raises(InspectionException)`
- Logging solo en CLI, no en dominio

---

## Decisión 13: Nombres Fully Qualified vs Simples

### Escogido: Propiedades computed en entidades

```python
@property
def fully_qualified_name(self) -> str:
    return f"{self.schema}.{self.name}"

# Uso
relation.source_fully_qualified  # "mydb.users"
```

**Beneficio:**
- Sin redundancia de datos (se calcula)
- Consistencia automática
- Tipado completo

---

## Testing Strategy

### Unit Tests (sin BD)
```python
def test_column_type_mapping():
    assert MySQLInspector._map_column_type("VARCHAR(255)") == ColumnType.VARCHAR
    assert MySQLInspector._map_column_type("UNKNOWN_TYPE") == ColumnType.UNKNOWN
```

### Integration Tests (con BD)
```python
def test_mysql_inspector_extracts_tables(mysql_db):
    inspector = MySQLInspector(host=..., database=mysql_db.name)
    db = inspector.inspect()
    assert len(db.schemas) > 0
    assert len(db.all_tables()) > 0
```

### Fixtures
```python
@pytest.fixture
def test_database():
    # Crea BD temporal con schema de prueba
    yield mysql.connect(...)
    # Limpia
```

---

## Performance Expectations

| Operación | BD Pequeña (<100 tablas) | BD Grande (>1000 tablas) |
|-----------|--------------------------|--------------------------|
| Introspección | <1s | 5-10s |
| Análisis relaciones | <100ms | 1-2s |
| Exportación Markdown | <500ms | 5-10s |
| Exportación JSON | <500ms | 5-10s |

Bottleneck: Número de queries SQL (N tablas = N+K queries)

**Optimización futura:**
```python
# Hoy: 1 query por tabla
for table in tables:
    columns = cursor.execute(f"SELECT ... WHERE TABLE_NAME = {table}")

# Futuro: 1 query total
cursor.execute("SELECT ... WHERE TABLE_SCHEMA = %s", database)
```

---

## Dependencias Externas - Justificación

| Package | Razón | Alternativa | Elegido |
|---------|-------|-------------|---------|
| mysql-connector-python | Oficial de MySQL | PyMySQL (lento) | ✓ |
| typer | CLI moderna | Click (antiguo) | ✓ |
| rich | Salida bonita | colorama (básico) | ✓ |
| pytest | Testing std | unittest (verbose) | ✓ |
| pydantic | Validación | marshmallow (pesado) | ✓ (opcional) |

---

## Compatibilidad Versionamiento

```
dbmanager/
├── __init__.py
│   __version__ = "0.1.0"  # Semantic Versioning
│
├── core/domain/
│   entities.py            # Schema public API
│
└── adapters/
    base.py               # DatabaseInspector = contrato estable
```

**Garantías:**
- v0.1.X: Backward compatible dentro de minor
- v0.2.0: Puede romper compatibilidad (antes de 1.0)
- v1.0.0: Estable, cambios documentados

---

## Conclusión

Esta arquitectura:
1. Prioriza **claridad** sobre "elegancia" innecesaria
2. Permite **extensión** sin modificación (OCP)
3. Facilita **testing** desacoplando dependencias
4. Escala a **nuevos motores** trivialmente
5. Produce **documentación verificable**

Es un producto, no un script. Durará años.
