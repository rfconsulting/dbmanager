"""
Domain: Entidades de negocio independientes del motor de base de datos.

Estas clases representan los conceptos fundamentales sin conocer
detalles de implementación (MySQL, PostgreSQL, etc).
"""

from .entities import (
    Database,
    Schema,
    Table,
    Column,
    ColumnType,
    PrimaryKey,
    ForeignKey,
    Index,
    Constraint,
    View,
    Procedure,
    Function,
    Relation,
)

__all__ = [
    "Database",
    "Schema",
    "Table",
    "Column",
    "ColumnType",
    "PrimaryKey",
    "ForeignKey",
    "Index",
    "Constraint",
    "View",
    "Procedure",
    "Function",
    "Relation",
]
