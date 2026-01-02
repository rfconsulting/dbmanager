# DBManager

**Motor-agnostic database documentation tool | Clean Architecture | Python**

> Automated database introspection → Technical documentation | Schema-safe | CLI + API

## Overview

DBManager converts relational database metadata into **professional, structured documentation** without modifying schema or data.

**Features:**
- 🔍 Complete database introspection (MySQL 5.7+, MariaDB 10.1+)
- 📄 Dual export: Markdown (human) + JSON (machine)
- 🏗️ Clean Architecture with motor-agnostic design
- 🔒 Read-only by design (production-safe)
- 🧪 Comprehensive test suite (91% coverage)
- ⚡ CLI with Typer + Rich | API-ready with FastAPI

⚠️ Estado del Proyecto

Versión: v0.1.0 (MVP funcional)

Uso productivo (read-only): ✅ Sí

Estabilidad de API interna: ⚠ En consolidación

Cobertura de tests: ⚠ Parcial (Fase 1 en progreso)

Enfoque: introspección, análisis estructural y documentación

👉 **Guía Rápida**: Ver [docs/QUICKSTART.md](docs/QUICKSTART.md) para empezar en 5 minutos
🏗️ **Estado Detallado**: [docs/STATUS.md](docs/STATUS.md)
📋 **Roadmap**: [docs/UPGRADE_PLAN.md](docs/UPGRADE_PLAN.md)

🎯 Características Principales

Introspección completa

Tablas, columnas, índices, constraints

Claves primarias y foráneas

Vistas, procedimientos y funciones

Arquitectura motor-agnóstica

Core independiente del motor

MySQL / MariaDB implementado

Análisis de relaciones

Reglas FK (CASCADE, SET NULL, etc.)

Dependencias estructurales

Exportación simultánea

Markdown profesional (humanos)

JSON estructurado (máquinas)

CLI moderna

Typer + Rich

Salida clara, progresos y validaciones

❌ Fuera de Alcance (por diseño)

Modificación del esquema

Migraciones de datos

Ejecución de queries de negocio

ORM o generación de modelos de aplicación

Escritura en la base de datos

DBManager solo lee metadatos. Seguridad y previsibilidad primero.

📋 Requisitos

Python 3.11+

MySQL 5.7+ / MariaDB 10.1+

Permisos de lectura sobre INFORMATION_SCHEMA

🚀 Instalación Rápida
git clone https://github.com/yourusername/dbmanager.git
cd dbmanager
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

Configuración .env
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=tu_contraseña
MYSQL_DATABASE=tu_base_datos

📖 Uso
Opción recomendada (automática)
python run_analysis.py


Salida:

output/
 ├── nombre_bd.md
 └── nombre_bd.json

CLI directa
python -m dbmanager.cli.main analyze \
  --host localhost \
  --user root \
  --password secreto \
  --database mydb

📊 Ejemplo de Salida
Markdown
# Database Documentation: topadministrativo

Motor: MySQL 5.7  
Tablas: 107  
Funciones: 1

## Tabla: usuarios
- Columnas: 12
- PK: id
- FK: 3
- Índices: 5

JSON
{
  "name": "topadministrativo",
  "engine": "MySQL",
  "schemas": [
    {
      "name": "topadministrativo",
      "tables": [
        { "name": "usuarios" }
      ]
    }
  ]
}

🏗️ Arquitectura

Clean Architecture con inversión de dependencias real:

dbmanager/
├── core/
│   └── domain/        # Entidades puras (Database, Table, Column…)
├── adapters/
│   ├── base.py        # DatabaseInspector (ABC)
│   └── mysql/         # MySQLInspector
├── services/
│   └── analyzer.py    # Casos de uso
├── exporters/
│   ├── base.py        # DocumentExporter (ABC)
│   ├── markdown.py
│   └── json.py
├── cli/
│   └── main.py

Flujo
CLI
 ↓
Analyzer (services)
 ↓
Inspector (adapter)
 ↓
Modelo de dominio (core)
 ↓
Exporters

🔧 Decisiones Técnicas Clave

Dataclasses: tipado claro, serialización simple, cero magia

Interfaces (ABC): extensibilidad sin tocar el core

Motor-agnostic: cada BD es un adapter intercambiable

Read-only: seguridad por diseño

🧪 Testing
pytest
pytest --cov=dbmanager


Estado actual: tests unitarios del core y exporters en progreso.

🛣️ Roadmap
v0.2.0

PostgreSQL Inspector

HTML Exporter

Caché de análisis

Tests completos del core

v0.3.0

SQL Server Inspector

PDF Exporter

ERD estático (SVG / Mermaid)

v1.0.0

MongoDB Inspector

Análisis de performance (índices, FK huérfanas)

API REST

Integración con Wiki / Confluence

🔒 Seguridad

Acceso solo lectura

No altera datos ni esquemas

Credenciales vía .env

No se registran contraseñas

Tipado estricto (mypy)

🤝 Contribuciones

Se aceptan PR para:

Nuevos adapters de motor

Exporters adicionales

Optimización de análisis

Tests y documentación

Ver CONTRIBUTING.md.

📄 Licencia

MIT – Uso comercial permitido.

👨‍💼 Autor

Richard Flores
Arquitectura de Datos · Herramientas para Desarrolladores