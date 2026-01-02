"""
Exportador Markdown: Genera documentación profesional en Markdown.

Genera:
- Índice
- Descripción general
- Esquemas y tablas
- Relaciones y dependencias
- Índices y constraints
- Vistas, procedimientos y funciones
"""

import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Any

from dbmanager.core.domain import Database, Schema, Table, View, Procedure, Function
from dbmanager.core.exceptions import ExportException
from .base import DocumentExporter


class MarkdownExporter(DocumentExporter):
    """Exporta documentación en Markdown."""

    def __init__(self, include_definitions: bool = False):
        """
        Args:
            include_definitions: Si incluir definiciones de vistas/procedimientos
        """
        self.include_definitions = include_definitions

    def export(self, database: Database, output_path: str) -> None:
        """Exporta documentación en Markdown."""
        try:
            output = Path(output_path)
            output.parent.mkdir(parents=True, exist_ok=True)

            md_content = self._generate_documentation(database)

            with open(output, "w", encoding="utf-8") as f:
                f.write(md_content)

        except Exception as e:
            raise ExportException(
                f"Error exportando a Markdown: {str(e)}"
            ) from e

    def get_format_name(self) -> str:
        return "Markdown"

    def _generate_documentation(self, database: Database) -> str:
        """Genera todo el contenido Markdown."""
        sections = []

        # Header
        sections.append(self._generate_header(database))

        # Tabla de contenidos
        sections.append(self._generate_toc(database))

        # Resumen ejecutivo
        sections.append(self._generate_summary(database))

        # Esquemas
        for schema in database.schemas:
            sections.append(self._generate_schema_section(database, schema))

        # Relaciones globales
        if database.relations:
            sections.append(self._generate_relationships_section(database))

        # Apéndices
        sections.append(self._generate_footer())

        return "\n\n".join(sections)

    def _generate_header(self, database: Database) -> str:
        """Genera el header del documento."""
        timestamp = (
            database.analyzed_at.strftime("%Y-%m-%d %H:%M:%S")
            if database.analyzed_at
            else "Unknown"
        )

        md = f"""# Documentación de Base de Datos: `{database.name}`

**Motor:** {database.motor} {database.version or ""}  
**Analizada:** {timestamp}  
**Duración del análisis:** {database.analysis_duration_ms}ms  
**Charset:** {database.charset or "N/A"}  
**Collation:** {database.collation or "N/A"}  

---

## Resumen de Contenidos

Este documento contiene la documentación técnica completa de la base de datos `{database.name}`, incluyendo:

- Estructura de esquemas y tablas
- Definiciones de columnas y tipos de datos
- Relaciones y dependencias
- Índices y constraints
- Vistas, procedimientos almacenados y funciones
"""
        return md

    def _generate_toc(self, database: Database) -> str:
        """Genera tabla de contenidos."""
        md = "## Tabla de Contenidos\n\n"

        for idx, schema in enumerate(database.schemas, 1):
            md += f"- [{schema.name}](#{schema.name.lower()})\n"
            for table in schema.tables:
                safe_name = f"{schema.name}-{table.name}".lower()
                md += f"  - [Tabla: {table.name}](#{safe_name})\n"

        if database.relations:
            md += "- [Relaciones Globales](#relaciones-globales)\n"

        return md

    def _generate_summary(self, database: Database) -> str:
        """Genera resumen estadístico."""
        md = f"""## Estadísticas Generales

| Métrica | Valor |
|---------|-------|
| Esquemas | {len(database.schemas)} |
| Tablas | {database.table_count} |
| Vistas | {database.view_count} |
| Procedimientos | {database.procedure_count} |
| Funciones | {database.function_count} |
| Relaciones (FK) | {len(database.relations)} |
"""
        return md

    def _generate_schema_section(self, database: Database, schema: Schema) -> str:
        """Genera sección para un esquema completo."""
        sections = []

        # Header
        sections.append(f"## {schema.name}\n")
        if schema.comment:
            sections.append(f"> {schema.comment}\n")

        sections.append(
            f"**Charset:** {schema.charset or 'N/A'}  "
            f"**Collation:** {schema.collation or 'N/A'}\n"
        )

        # Tablas
        if schema.tables:
            sections.append(f"### Tablas ({len(schema.tables)})\n")
            for table in schema.tables:
                sections.append(self._generate_table_section(schema, table))

        # Vistas
        if schema.views:
            sections.append(f"### Vistas ({len(schema.views)})\n")
            for view in schema.views:
                sections.append(self._generate_view_section(schema, view))

        # Procedimientos
        if schema.procedures:
            sections.append(f"### Procedimientos Almacenados ({len(schema.procedures)})\n")
            for proc in schema.procedures:
                sections.append(self._generate_procedure_section(schema, proc))

        # Funciones
        if schema.functions:
            sections.append(f"### Funciones ({len(schema.functions)})\n")
            for func in schema.functions:
                sections.append(self._generate_function_section(schema, func))

        return "\n".join(sections)

    def _generate_table_section(self, schema: Schema, table: Table) -> str:
        """Genera documentación de una tabla."""
        safe_name = f"{schema.name}-{table.name}".lower()
        sections = []

        # Título
        sections.append(f"#### Tabla: `{table.name}`\n")
        if table.comment:
            sections.append(f"> {table.comment}\n")

        # Metadata
        meta_items = []
        if table.created_at:
            meta_items.append(f"**Creada:** {table.created_at.strftime('%Y-%m-%d')}")
        if table.row_count is not None:
            meta_items.append(f"**Filas:** {table.row_count:,}")

        if meta_items:
            sections.append(" | ".join(meta_items) + "\n")

        # Columnas
        sections.append("**Columnas:**\n")
        columns_table = self._generate_columns_table(table)
        sections.append(columns_table)

        # Clave primaria
        if table.primary_key:
            pk_cols = ", ".join(f"`{col}`" for col in table.primary_key.columns)
            sections.append(f"\n**Clave Primaria:** {pk_cols}\n")

        # Claves foráneas
        if table.foreign_keys:
            sections.append("\n**Claves Foráneas:**\n")
            for fk in table.foreign_keys:
                local_cols = ", ".join(f"`{col}`" for col in fk.local_columns)
                ref_cols = ", ".join(f"`{col}`" for col in fk.referenced_columns)
                ref_table = f"`{fk.referenced_schema}.{fk.referenced_table}`" if fk.referenced_schema else f"`{fk.referenced_table}`"
                sections.append(
                    f"- **{fk.name}:** {local_cols} → {ref_table}({ref_cols})\n"
                )
                if fk.on_delete:
                    sections.append(f"  - ON DELETE: {fk.on_delete}\n")
                if fk.on_update:
                    sections.append(f"  - ON UPDATE: {fk.on_update}\n")

        # Índices
        if table.indexes:
            sections.append("\n**Índices:**\n")
            for idx in table.indexes:
                cols = ", ".join(f"`{col}`" for col in idx.columns)
                unique_mark = " (UNIQUE)" if idx.is_unique else ""
                sections.append(f"- `{idx.name}`: {cols}{unique_mark}\n")

        # Constraints
        if table.constraints:
            sections.append("\n**Constraints:**\n")
            for constraint in table.constraints:
                cols = ", ".join(f"`{col}`" for col in constraint.columns)
                sections.append(f"- `{constraint.name}` ({constraint.type}): {cols}\n")

        sections.append("\n---\n")

        return "".join(sections)

    def _generate_columns_table(self, table: Table) -> str:
        """Genera tabla de columnas."""
        md = (
            "| Columna | Tipo | Nullable | Default | Comentario |\n"
            "|---------|------|----------|---------|------------|\n"
        )

        for col in table.columns:
            col_type = col.original_type or col.column_type.value
            nullable = "✓" if col.nullable else "✗"
            default = col.default_value or "-"
            comment = col.comment or "-"

            md += f"| `{col.name}` | {col_type} | {nullable} | {default} | {comment} |\n"

        return md

    def _generate_view_section(self, schema: Schema, view: View) -> str:
        """Genera documentación de una vista."""
        sections = []

        sections.append(f"#### Vista: `{view.name}`\n")
        if view.comment:
            sections.append(f"> {view.comment}\n")

        if view.definition and self.include_definitions:
            sections.append("**Definición:**\n")
            sections.append(f"```sql\n{view.definition}\n```\n")

        # Columnas
        if view.columns:
            sections.append("**Columnas:**\n")
            columns_table = self._generate_columns_table(
                Table(name=view.name, schema=view.schema, columns=view.columns)
            )
            sections.append(columns_table)

        sections.append("\n---\n")

        return "".join(sections)

    def _generate_procedure_section(self, schema: Schema, proc: Procedure) -> str:
        """Genera documentación de un procedimiento."""
        sections = []

        sections.append(f"#### Procedimiento: `{proc.name}`\n")
        if proc.comment:
            sections.append(f"> {proc.comment}\n")

        if proc.definition and self.include_definitions:
            sections.append("**Definición:**\n")
            sections.append(f"```sql\n{proc.definition}\n```\n")

        if proc.parameters:
            sections.append("**Parámetros:**\n")
            for param_name, param_type in proc.parameters.items():
                sections.append(f"- `{param_name}`: {param_type}\n")

        sections.append("\n---\n")

        return "".join(sections)

    def _generate_function_section(self, schema: Schema, func: Function) -> str:
        """Genera documentación de una función."""
        sections = []

        sections.append(f"#### Función: `{func.name}`\n")
        if func.comment:
            sections.append(f"> {func.comment}\n")

        if func.return_type:
            sections.append(f"**Retorna:** `{func.return_type}`\n")

        if func.definition and self.include_definitions:
            sections.append("**Definición:**\n")
            sections.append(f"```sql\n{func.definition}\n```\n")

        if func.parameters:
            sections.append("**Parámetros:**\n")
            for param_name, param_type in func.parameters.items():
                sections.append(f"- `{param_name}`: {param_type}\n")

        sections.append("\n---\n")

        return "".join(sections)

    def _generate_relationships_section(self, database: Database) -> str:
        """Genera sección de relaciones globales."""
        sections = ["## Relaciones Globales\n"]

        sections.append("### Relaciones por Tabla\n")

        for relation in database.relations:
            source = relation.source_fully_qualified
            target = relation.target_fully_qualified
            fk_name = relation.foreign_key.name

            local_cols = ", ".join(f"`{c}`" for c in relation.foreign_key.local_columns)
            ref_cols = ", ".join(f"`{c}`" for c in relation.foreign_key.referenced_columns)

            sections.append(
                f"- **{fk_name}:** `{source}`({local_cols}) "
                f"→ `{target}`({ref_cols})\n"
            )

        return "".join(sections)

    def _generate_footer(self) -> str:
        """Genera pie de página."""
        return f"""## Información de Generación

- **Generado por:** DBManager v0.1.0
- **Fecha:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- **Este documento fue generado automáticamente. No editar manualmente.**

---

*Documentación técnica de base de datos | DBManager*
"""
