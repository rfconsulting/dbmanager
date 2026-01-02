"""
Analizador de bases de datos: Orquesta la introspección y análisis.

Responsabilidades:
- Coordinar inspección con el adapter
- Construir grafo de relaciones
- Detectar patrones y anomalías
"""

from typing import Dict, List, Set, Tuple
from datetime import datetime
from collections import defaultdict

from dbmanager.core.domain import (
    Database,
    Schema,
    Table,
    Relation,
    ForeignKey,
)
from dbmanager.adapters.base import DatabaseInspector
from dbmanager.core.exceptions import InspectionException


class DatabaseAnalyzer:
    """Orquesta el análisis completo de una base de datos."""

    def __init__(self, inspector: DatabaseInspector):
        """
        Args:
            inspector: Implementación del inspector para el motor específico.
        """
        self.inspector = inspector

    def analyze(self) -> Database:
        """
        Ejecuta análisis completo de la base de datos.

        Returns:
            Database: Modelo analizado con relaciones y patrones detectados.

        Raises:
            InspectionException: Si falla el análisis.
        """
        # Inspeccionar base de datos cruda
        database = self.inspector.inspect()

        # Enriquecer con análisis adicional
        self._analyze_relationships(database)
        self._detect_orphaned_tables(database)
        self._analyze_table_dependencies(database)

        return database

    def _analyze_relationships(self, database: Database) -> None:
        """Analiza y enriquece relaciones entre tablas."""
        # Las relaciones ya se construyeron en el inspector,
        # pero aquí podemos agregar lógica adicional de análisis
        pass

    def _detect_orphaned_tables(self, database: Database) -> None:
        """Detecta tablas sin relaciones (tablas huérfanas)."""
        # Podría ser útil para documentación o auditoría
        pass

    def _analyze_table_dependencies(self, database: Database) -> None:
        """Analiza el orden de dependencias entre tablas."""
        # Podría usarse para determinar orden de exports/imports
        pass


class RelationshipBuilder:
    """Construye grafo de relaciones entre entidades."""

    def __init__(self, database: Database):
        self.database = database

    def get_table_dependencies(self, table_name: str, schema_name: str) -> List[str]:
        """
        Obtiene todas las tablas de las que depende una tabla.

        Args:
            table_name: Nombre de la tabla
            schema_name: Nombre del esquema

        Returns:
            Lista de nombres completamente cualificados de tablas dependientes.
        """
        dependencies = set()

        schema = self.database.get_schema(schema_name)
        if not schema:
            return []

        table = schema.get_table(table_name)
        if not table:
            return []

        # Tablas referenciadas por claves foráneas
        for fk in table.foreign_keys:
            fq_name = f"{fk.referenced_schema or schema_name}.{fk.referenced_table}"
            dependencies.add(fq_name)

        # Tablas que referencian esta tabla
        for other_table in schema.tables:
            for fk in other_table.foreign_keys:
                if (fk.referenced_table == table_name and
                    (fk.referenced_schema or schema_name) == schema_name):
                    dependencies.add(f"{schema_name}.{other_table.name}")

        return sorted(list(dependencies))

    def get_dependency_chain(
        self, table_name: str, schema_name: str, max_depth: int = 5
    ) -> Dict[str, List[str]]:
        """
        Obtiene la cadena de dependencias hasta cierta profundidad.

        Args:
            table_name: Tabla inicial
            schema_name: Esquema
            max_depth: Profundidad máxima de búsqueda

        Returns:
            Dict donde claves son tablas y valores son sus dependencias.
        """
        result = defaultdict(list)
        visited = set()

        def traverse(table: str, schema: str, depth: int) -> None:
            if depth > max_depth or f"{schema}.{table}" in visited:
                return

            visited.add(f"{schema}.{table}")
            deps = self.get_table_dependencies(table, schema)
            result[f"{schema}.{table}"] = deps

            for dep in deps:
                dep_schema, dep_table = dep.split(".")
                traverse(dep_table, dep_schema, depth + 1)

        traverse(table_name, schema_name, 1)
        return dict(result)


class DependencyDetector:
    """Detecta y analiza dependencias entre objetos."""

    def __init__(self, database: Database):
        self.database = database

    def detect_circular_dependencies(self) -> List[Tuple[str, str]]:
        """
        Detecta referencias circulares entre tablas.

        Returns:
            Lista de tuplas (tabla1, tabla2) que se referencian mutuamente.
        """
        circular = []

        for table in self.database.all_tables():
            for fk in table.foreign_keys:
                # Buscar si la tabla referenciada también referencia de vuelta
                ref_schema = fk.referenced_schema or table.schema
                ref_table = self.database.get_schema(ref_schema).get_table(
                    fk.referenced_table
                )

                if ref_table:
                    for ref_fk in ref_table.foreign_keys:
                        if (ref_fk.referenced_table == table.name and
                            (ref_fk.referenced_schema or ref_schema) == table.schema):
                            pair = tuple(
                                sorted([
                                    f"{table.schema}.{table.name}",
                                    f"{ref_schema}.{fk.referenced_table}",
                                ])
                            )
                            if pair not in circular:
                                circular.append(pair)

        return circular

    def detect_orphaned_tables(self) -> List[str]:
        """
        Detecta tablas sin relaciones (entrada ni salida).

        Returns:
            Lista de nombres completamente cualificados.
        """
        orphaned = []

        for table in self.database.all_tables():
            has_fk = len(table.foreign_keys) > 0

            # Verificar si algo la referencia
            has_references = any(
                fk.referenced_table == table.name and
                (fk.referenced_schema or table.schema) == table.schema
                for t in self.database.all_tables()
                for fk in t.foreign_keys
            )

            if not has_fk and not has_references:
                orphaned.append(table.fully_qualified_name)

        return orphaned

    def get_impact_analysis(self, table_name: str, schema_name: str) -> Dict:
        """
        Analiza el impacto de eliminar una tabla.

        Args:
            table_name: Tabla a analizar
            schema_name: Esquema

        Returns:
            Dict con información de impacto.
        """
        tables_that_reference = []
        referenced_tables = []

        for table in self.database.all_tables():
            for fk in table.foreign_keys:
                if (fk.referenced_table == table_name and
                    (fk.referenced_schema or table.schema) == schema_name):
                    tables_that_reference.append(
                        f"{table.schema}.{table.name}"
                    )

        schema = self.database.get_schema(schema_name)
        if schema:
            target_table = schema.get_table(table_name)
            if target_table:
                referenced_tables = [
                    f"{fk.referenced_schema or schema_name}.{fk.referenced_table}"
                    for fk in target_table.foreign_keys
                ]

        return {
            "table": f"{schema_name}.{table_name}",
            "tables_that_reference": tables_that_reference,
            "tables_referenced": referenced_tables,
            "impact_level": "HIGH" if tables_that_reference else "LOW",
        }
