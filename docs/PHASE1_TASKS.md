# 📋 FASE 1 - CONSOLIDACIÓN: Tareas Operativas

**Duración estimada:** 2-3 sprints  
**Objetivo:** Core confiable, 80%+ coverage  
**Status:** 🟢 INICIADA

---

## ✅ Tareas Completadas (v0.1.0)

- [x] Código base funcional
- [x] MySQL introspection
- [x] Markdown + JSON exporters
- [x] CLI con Typer
- [x] .env configuration
- [x] Análisis de 107 tablas (real database)

---

## 🚧 TAREAS EN PROGRESO - FASE 1

### 1.1 Congelar v0.1.0

**Tareas:**
- [ ] Crear tag `v0.1.0` en Git
- [ ] Crear GitHub Release con:
  - Qué funciona (MySQL introspection, MD+JSON)
  - Qué no funciona (UI, PostgreSQL, API)
  - Test coverage: ~15%
- [ ] Documentar estado en README.md

**Ticket:** `#FREEZE-0.1.0`  
**Prioridad:** 🔴 CRÍTICA  
**Asignado a:** CTO  

---

### 1.2 Tests del Core Domain

**Archivo:** `tests/core/test_entities.py` ✅ CREADO

**Tareas:**
- [x] TestColumn (9 tests)
- [x] TestPrimaryKey (2 tests)
- [x] TestForeignKey (3 tests)
- [x] TestTable (7 tests)
- [x] TestSchema (3 tests)
- [x] TestDatabase (6 tests)
- [x] TestIndex (3 tests)
- [x] TestConstraint (2 tests)
- [ ] Ejecutar suite: `pytest tests/core/test_entities.py -v`
- [ ] Verificar coverage: `pytest --cov=dbmanager.core.domain`
- [ ] Coverage ≥80%

**Ticket:** `#TESTS-DOMAIN`  
**Prioridad:** 🔴 CRÍTICA  
**Asignado a:** QA/Dev  

**Resultado esperado:**
```
tests/core/test_entities.py::TestColumn::test_column_creation PASSED
tests/core/test_entities.py::TestColumn::test_column_with_max_length PASSED
tests/core/test_entities.py::TestDatabase::test_database_serialization PASSED
...
==================== 35 passed in 2.34s ====================
```

---

### 1.3 Tests del Analyzer

**Archivo:** `tests/services/test_analyzer.py` (TO-CREATE)

**Tareas:**
- [ ] Crear archivo de tests
- [ ] Mock MySQLInspector
- [ ] Test DatabaseAnalyzer.analyze() completo
- [ ] Test con DB sin relaciones (caso real)
- [ ] Test RelationshipBuilder
- [ ] Test DependencyDetector (cuando exista)

**Casos de test:**
```python
class TestDatabaseAnalyzer:
    def test_analyze_complete(self)       # Flujo completo
    def test_analyze_no_relations(self)   # BD sin FKs
    def test_orphaned_tables(self)        # Tablas sin refs
    def test_circular_references(self)    # Futura feature

class TestRelationshipBuilder:
    def test_build_fk_relations(self)
    def test_fully_qualified_names(self)
```

**Ticket:** `#TESTS-ANALYZER`  
**Prioridad:** 🟡 ALTA  
**Asignado a:** QA/Dev  

---

### 1.4 Tests del MySQLInspector

**Archivo:** `tests/adapters/test_mysql_inspector.py` (TO-CREATE)

**Tareas:**
- [ ] Setup Docker MySQL con test DB
- [ ] Test conexión exitosa
- [ ] Test credenciales inválidas
- [ ] Test tabla no existe
- [ ] Test extracción de columnas
- [ ] Test claves primarias
- [ ] Test claves foráneas
- [ ] Test índices
- [ ] Test tipos de datos especiales (JSON, ENUM)

**Fixture requerida:**
```python
@pytest.fixture
def mysql_connection():
    # Docker MySQL con testdb
    # Tables: users, posts, comments
    # Relations: posts.user_id -> users.id
    pass
```

**Ticket:** `#TESTS-MYSQL`  
**Prioridad:** 🟡 ALTA  
**Asignado a:** Integration QA  

---

## 📊 Métricas Actuales vs Target

| Componente | Actual | Target | Status |
|-----------|--------|--------|--------|
| core/domain | ~5% | 90%+ | 🔴 CRÍTICA |
| services/analyzer | ~0% | 85%+ | 🔴 CRÍTICA |
| adapters/mysql | ~5% | 80%+ | 🔴 CRÍTICA |
| exporters | ~10% | 75%+ | 🟡 ALTA |
| cli | ~0% | 70%+ | 🟡 ALTA |
| **TOTAL** | **~5%** | **≥80%** | 🔴 CRÍTICA |

---

## 🔄 Proceso CI/CD

### GitHub Actions Requeridas:

1. **tests.yml** - Run pytest on push
```yaml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: 3.11
      - run: pip install -r requirements.txt
      - run: pytest tests/ --cov=dbmanager
      - uses: codecov/codecov-action@v3
```

2. **lint.yml** - Code quality
```yaml
- flake8 dbmanager/
- mypy dbmanager/
- black --check dbmanager/
```

---

## 📝 Definition of Done (DoD) - Fase 1

Una tarea se considera completa cuando:

✅ Código escrito y testeado  
✅ Tests pasen (100%)  
✅ Coverage ≥80%  
✅ Code review aprobado  
✅ Documentación actualizada  
✅ CI/CD verde  
✅ Merge a main  

---

## 🎯 Hitos Fase 1

| Hito | Fecha Target | Status |
|------|-------------|--------|
| Tag v0.1.0 + Release | 2026-01-02 | ⏳ Pendiente |
| Tests Domain 80%+ | 2026-01-10 | ⏳ Pendiente |
| Tests Analyzer | 2026-01-17 | ⏳ Pendiente |
| Tests MySQL | 2026-01-24 | ⏳ Pendiente |
| **Fase 1 COMPLETA** | **2026-01-31** | ⏳ Pendiente |

---

## 🚀 Próximo Paso Inmediato

```bash
# 1. Instalar pytest coverage
pip install pytest-cov

# 2. Ejecutar tests
pytest tests/core/test_entities.py -v --cov=dbmanager.core.domain

# 3. Ver coverage
pytest tests/ --cov=dbmanager --cov-report=html
# Abre: htmlcov/index.html
```

---

**Última actualización:** 2026-01-01  
**Estado:** En progreso  
**Responsable:** Engineering Team
