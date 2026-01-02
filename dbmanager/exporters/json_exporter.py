"""Exportador JSON: Exporta modelo de dominio a JSON estructurado."""

import json
from pathlib import Path
from dataclasses import asdict, fields
from datetime import datetime
from typing import Any

from dbmanager.core.domain import Database
from dbmanager.core.exceptions import ExportException
from .base import DocumentExporter


class JSONExporter(DocumentExporter):
    """Exporta modelo a JSON para consumo programático."""

    def export(self, database: Database, output_path: str) -> None:
        """Exporta modelo a JSON."""
        try:
            output = Path(output_path)
            output.parent.mkdir(parents=True, exist_ok=True)

            # Convertir a dict y serializar
            data = self._serialize_database(database)

            with open(output, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, default=str, ensure_ascii=False)

        except Exception as e:
            raise ExportException(
                f"Error exportando a JSON: {str(e)}"
            ) from e

    def get_format_name(self) -> str:
        return "JSON"

    def _serialize_database(self, database: Database) -> dict:
        """Serializa la base de datos a diccionario."""
        return {
            "metadata": {
                "name": database.name,
                "motor": database.motor,
                "version": database.version,
                "charset": database.charset,
                "collation": database.collation,
                "analyzed_at": (
                    database.analyzed_at.isoformat()
                    if database.analyzed_at
                    else None
                ),
                "analysis_duration_ms": database.analysis_duration_ms,
            },
            "statistics": {
                "schemas": len(database.schemas),
                "tables": database.table_count,
                "views": database.view_count,
                "procedures": database.procedure_count,
                "functions": database.function_count,
                "relations": len(database.relations),
            },
            "schemas": [
                self._serialize_schema(schema)
                for schema in database.schemas
            ],
            "relations": [
                self._serialize_relation(relation)
                for relation in database.relations
            ],
        }

    def _serialize_schema(self, schema):
        """Serializa un esquema."""
        return {
            "name": schema.name,
            "charset": schema.charset,
            "collation": schema.collation,
            "created_at": (
                schema.created_at.isoformat() if schema.created_at else None
            ),
            "tables": [
                self._serialize_table(table)
                for table in schema.tables
            ],
            "views": [
                self._serialize_view(view)
                for view in schema.views
            ],
            "procedures": [
                self._serialize_procedure(proc)
                for proc in schema.procedures
            ],
            "functions": [
                self._serialize_function(func)
                for func in schema.functions
            ],
        }

    def _serialize_table(self, table):
        """Serializa una tabla."""
        return {
            "name": table.name,
            "schema": table.schema,
            "comment": table.comment,
            "row_count": table.row_count,
            "created_at": table.created_at.isoformat() if table.created_at else None,
            "updated_at": table.updated_at.isoformat() if table.updated_at else None,
            "columns": [
                self._serialize_column(col)
                for col in table.columns
            ],
            "primary_key": (
                self._serialize_pk(table.primary_key)
                if table.primary_key
                else None
            ),
            "foreign_keys": [
                self._serialize_fk(fk)
                for fk in table.foreign_keys
            ],
            "indexes": [
                self._serialize_index(idx)
                for idx in table.indexes
            ],
            "constraints": [
                self._serialize_constraint(c)
                for c in table.constraints
            ],
        }

    def _serialize_column(self, column):
        """Serializa una columna."""
        return {
            "name": column.name,
            "type": column.column_type.value,
            "original_type": column.original_type,
            "nullable": column.nullable,
            "default_value": column.default_value,
            "max_length": column.max_length,
            "precision": column.precision,
            "scale": column.scale,
            "is_autoincrement": column.is_autoincrement,
            "comment": column.comment,
        }

    def _serialize_pk(self, pk):
        """Serializa clave primaria."""
        return {
            "name": pk.name,
            "columns": pk.columns,
            "comment": pk.comment,
        }

    def _serialize_fk(self, fk):
        """Serializa clave foránea."""
        return {
            "name": fk.name,
            "local_columns": fk.local_columns,
            "referenced_schema": fk.referenced_schema,
            "referenced_table": fk.referenced_table,
            "referenced_columns": fk.referenced_columns,
            "on_delete": fk.on_delete,
            "on_update": fk.on_update,
            "comment": fk.comment,
        }

    def _serialize_index(self, index):
        """Serializa índice."""
        return {
            "name": index.name,
            "columns": index.columns,
            "is_unique": index.is_unique,
            "is_primary": index.is_primary,
            "comment": index.comment,
        }

    def _serialize_constraint(self, constraint):
        """Serializa constraint."""
        return {
            "name": constraint.name,
            "type": constraint.type,
            "columns": constraint.columns,
            "definition": constraint.definition,
            "comment": constraint.comment,
        }

    def _serialize_view(self, view):
        """Serializa vista."""
        return {
            "name": view.name,
            "schema": view.schema,
            "comment": view.comment,
            "definition": view.definition,
            "created_at": view.created_at.isoformat() if view.created_at else None,
            "columns": [
                self._serialize_column(col)
                for col in view.columns
            ],
        }

    def _serialize_procedure(self, proc):
        """Serializa procedimiento."""
        return {
            "name": proc.name,
            "schema": proc.schema,
            "comment": proc.comment,
            "definition": proc.definition,
            "parameters": proc.parameters,
            "created_at": proc.created_at.isoformat() if proc.created_at else None,
        }

    def _serialize_function(self, func):
        """Serializa función."""
        return {
            "name": func.name,
            "schema": func.schema,
            "comment": func.comment,
            "return_type": func.return_type,
            "definition": func.definition,
            "parameters": func.parameters,
            "created_at": func.created_at.isoformat() if func.created_at else None,
        }

    def _serialize_relation(self, relation):
        """Serializa relación."""
        return {
            "name": relation.name,
            "source_table": relation.source_table,
            "source_schema": relation.source_schema,
            "target_table": relation.target_table,
            "target_schema": relation.target_schema,
            "cardinality": relation.cardinality,
            "type": relation.type,
            "foreign_key": self._serialize_fk(relation.foreign_key),
        }
