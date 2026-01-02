# 🗺️ DBManager v0.2.0 - Upgrade Plan

**Estado:** v0.1.0 (MVP funcional)  
**Objetivo:** v0.2.0 (Producción lista)  
**Principio:** No sumar features, blindar lo existente.

---

## 🎯 Visión General

```
v0.1.0 (actual)
    ↓
[FASE 1] Consolidación: Tests + Core Domain
    ↓
[FASE 2] API REST: Backend estable
    ↓
[FASE 3] Web UI: Frontend React
    ↓
[FASE 4] Motores: PostgreSQL validator
    ↓
[FASE 5] Hardening: Performance + Security
    ↓
v0.2.0 (Enterprise-ready)
```

---

## 🧱 FASE 1 - CONSOLIDACIÓN (Crítica)

**Duración estimada:** 2-3 sprints  
**Criterio de salida:** 80%+ test coverage, core confiable

### 1.1 Congelar v0.1.0

- [ ] Crear tag `v0.1.0` en Git
- [ ] Release notes en GitHub
- [ ] Documentar:
  - Qué hace (MySQL introspection, MD+JSON export)
  - Qué NO hace (PostgreSQL, web UI, API)
  - Test coverage (actual: ~10%)
  - Motores: MySQL 5.7+ / MariaDB

### 1.2 Tests del Core Domain ⭐ PRIORITARIO

**Archivos a testear:**
- `dbmanager/core/domain/entities.py`

**Tests requeridos:**

```python
# tests/core/domain/test_entities.py

class TestDatabase:
    def test_creation(self)
    def test_schema_lookup(self)
    def test_table_count_property(self)
    def test_serialization_to_dict(self)

class TestSchema:
    def test_creation(self)
    def test_table_lookup(self)
    def test_immutability(self)

class TestTable:
    def test_column_lookup(self)
    def test_primary_key(self)
    def test_foreign_keys(self)
    def test_json_serialization(self)

class TestColumn:
    def test_type_enum(self)
    def test_nullable_validation(self)
    def test_auto_increment(self)

class TestRelation:
    def test_cardinality(self)
    def test_fully_qualified_names(self)
```

**Métrica de éxito:** ≥ 80% coverage

### 1.3 Tests del Analyzer

**Archivo:**
- `tests/services/test_analyzer.py`

**Casos:**
- Análisis completo con mock MySQLInspector
- Detección de relaciones FK
- Base de datos sin relaciones (caso real)
- Tablas huérfanas
- Circular references (futuro)

### 1.4 Tests del MySQLInspector

**Archivo:**
- `tests/adapters/test_mysql_inspector.py`

**Casos:**
- [ ] Conexión exitosa
- [ ] Conexión fallida (credenciales inválidas)
- [ ] Base de datos no existe
- [ ] Tabla con múltiples columnas
- [ ] Claves foráneas complejas
- [ ] Índices únicos
- [ ] Manejo de tipos de datos especiales (JSON, ENUM, etc.)

**Fixture:** Docker MySQL con DB de prueba

### Resultado Fase 1

```
✅ Core confiable (80%+ coverage)
✅ Tests para refactor futuro
✅ Base lista para cambios
```

---

## 🔌 FASE 2 - API REST (Expandir)

**Duración:** 1-2 sprints  
**Stack:** FastAPI + Pydantic

### 2.1 Contrato Público

**Archivo:** `docs/CORE_CONTRACT.md`

```markdown
# Core Contract - DBManager v0.2.0

## Entidades Estables

### Database
- `name: str` - STABLE
- `schemas: List[Schema]` - STABLE
- `relations: List[Relation]` - EXPERIMENTAL
- `motor: str` - STABLE

### Schema
- `name: str` - STABLE
- `tables: List[Table]` - STABLE

### Table
- `name: str` - STABLE
- `columns: List[Column]` - STABLE
- `primary_key: Optional[PrimaryKey]` - STABLE
- `foreign_keys: List[ForeignKey]` - STABLE

## Campos Experimentales

- `Database.relations`
- `Database.analysis_duration_ms`

## Cambios Futuros

- Agregar `table.row_count` validado
- Agregar `schema.charset` desde MySQL
```

### 2.2 API REST Mínima

**Estructura:**

```
dbmanager/api/
├── __init__.py
├── main.py              # FastAPI app
├── schemas.py           # Pydantic models
├── routes/
│   ├── __init__.py
│   └── analyze.py       # POST /analyze
└── dependencies.py      # DI setup
```

**Endpoint principal:**

```python
# POST /api/v1/analyze
{
  "host": "localhost",
  "port": 3306,
  "user": "root",
  "password": "xxx",
  "database": "mydb"
}

# Response 200
{
  "status": "success",
  "data": {
    "database": { ... },  # Full Database object
    "duration_ms": 5000
  }
}

# Response 400
{
  "status": "error",
  "error": "Connection refused"
}
```

### 2.3 Versionado Semántico

**Adoptar SemVer:**

```
v0.2.0
  │
  ├─ 0 (MAJOR) = Breaking changes in Core Contract
  ├─ 2 (MINOR) = New motors / exporters (backward-compatible)
  └─ 0 (PATCH) = Fixes (no new functionality)
```

### Resultado Fase 2

```
✅ API estable (v1)
✅ Contrato definido
✅ Listo para frontend
```

---

## 🌐 FASE 3 - WEB UI (Hacerlo visible)

**Duración:** 2-3 sprints  
**Stack:** React 18 + TypeScript + Vite

### 3.1 Backend Preparado

- [ ] Endpoint `/api/v1/analyze`
- [ ] Endpoint `/api/v1/download/markdown`
- [ ] Endpoint `/api/v1/download/json`
- [ ] Manejo de errores estándar

### 3.2 Frontend MVP

**Pantallas:**

1. **Conexión**
   - Form: host, port, user, password, database
   - Test connection button
   - Save to recent

2. **Análisis**
   - Spinner durante análisis
   - Progress feedback
   - Cancel button

3. **Resultados**
   - Árbol de tablas (filtrable)
   - Vista de columnas
   - Vista de relaciones
   - Preview Markdown

4. **Export**
   - Download MD
   - Download JSON
   - Copy to clipboard

### 3.3 Visualización

- **ERD básico:** Mermaid (diagrama ER)
- **Dependency graph:** Cytoscape (relaciones)

### Resultado Fase 3

```
✅ UI usable
✅ Demo vendible
✅ No-devs pueden usar
```

---

## 🧩 FASE 4 - NUEVOS MOTORES (Validar arquitectura)

**Duración:** 2-3 sprints

### 4.1 PostgreSQL Inspector

```
dbmanager/adapters/postgresql/
├── __init__.py          # PostgreSQLInspector
└── queries.py           # pg_catalog queries
```

**Validar que:**
- [ ] Reutiliza DatabaseAnalyzer sin cambios
- [ ] Exporters funcionan sin modificación
- [ ] No hay si-entonces en el core
- [ ] Agregar PostgreSQL fue trivial

👉 **Si esto duele = arquitectura deficiente**

### 4.2 SQL Server (posterior)

- Adapter SQL Server
- Mapeo de tipos específicos
- Constraints de SQL Server

### Resultado Fase 4

```
✅ Arquitectura validada
✅ Motor-agnostic confirmado
✅ Credibilidad técnica alta
```

---

## 🔐 FASE 5 - HARDENING

- Caché de análisis (Redis ready)
- Soporte para BDs grandes (streaming)
- Logs estructurados (JSON)
- Configuración avanzada
- Security hardening
- Documentation for enterprises

---

## 📋 CHECKLIST - PRÓXIMOS PASOS

### Inmediato (Hoy)

- [ ] Crear `milestone v0.2.0` en GitHub
- [ ] Crear issues por Fase
- [ ] Crear rama `develop` para v0.2.0
- [ ] Configurar GitHub Actions para tests

### Semana 1 (Fase 1 inicio)

- [ ] Setup pytest
- [ ] Crear `tests/` estructura
- [ ] Primeros tests del Domain
- [ ] Coverage en CI/CD

### Sprint 1 (Fase 1 completa)

- [ ] 80%+ coverage en core
- [ ] Tag v0.1.0 (freeze)
- [ ] Release notes publicadas
- [ ] Rama main estable

---

## 🎓 Principios Operativos

1. **No avanzes sin tests**
   - Fase 1 es obligatoria
   - 80% coverage mínimo

2. **Contrato primero**
   - Define lo estable antes de API
   - Cambia el core felizmente después

3. **Backend antes que UI**
   - API sólida = UI simple
   - UI puede llegar después

4. **Valida arquitectura**
   - PostgreSQL es el prueba de fuego
   - Si duele, refactoriza ahora

5. **Semver desde el inicio**
   - Comunica qué es estable
   - Evita sorpresas en v1.0

---

## 📈 Métricas de Éxito

| Fase | Métrica | Target |
|------|---------|--------|
| 1 | Test coverage | ≥80% |
| 2 | API endpoints | ≥3 |
| 3 | UI pantallas | ≥4 |
| 4 | Motores | ≥2 |
| 5 | Perf queries | <5s |

---

## 🚀 Release Timeline

```
v0.1.0 (actual)    - Congelado
  │
  ├─ [Feb 2026] v0.2.0-alpha  (Fase 1 + 2 completas)
  │
  ├─ [Mar 2026] v0.2.0-beta   (Fase 3 + 4 parciales)
  │
  └─ [Apr 2026] v0.2.0        (Producción lista)
```

---

**Última revisión:** 2026-01-01  
**Estado:** Plan inicial  
**Próximo paso:** Crear GitHub issues
