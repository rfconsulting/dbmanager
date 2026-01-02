"""
Entidades de dominio: Representación neutral de estructuras de bases de datos.

Decisiones de diseño:
- Dataclasses para simplicidad y serialización automática
- Tipado completo con typing
- Inmutabilidad donde sea posible
- Sin lógica de negocio compleja, solo representación
- Compatible con JSON serialization
"""

from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any
from enum import Enum
from datetime import datetime


class ColumnType(Enum):
    """Tipos de datos neutralizados (mapeables a MySQL, PostgreSQL, etc)."""

    # Numéricos
    INTEGER = "INTEGER"
    BIGINT = "BIGINT"
    DECIMAL = "DECIMAL"
    FLOAT = "FLOAT"

    # Cadenas
    VARCHAR = "VARCHAR"
    CHAR = "CHAR"
    TEXT = "TEXT"
    LONGTEXT = "LONGTEXT"

    # Temporales
    DATE = "DATE"
    DATETIME = "DATETIME"
    TIMESTAMP = "TIMESTAMP"
    TIME = "TIME"

    # Booleano
    BOOLEAN = "BOOLEAN"

    # JSON
    JSON = "JSON"

    # Binarios
    BLOB = "BLOB"
    BINARY = "BINARY"

    # Especiales
    ENUM = "ENUM"
    SET = "SET"
    UUID = "UUID"

    # Por defecto
    UNKNOWN = "UNKNOWN"


@dataclass
class Column:
    """Representa una columna de tabla."""

    name: str
    column_type: ColumnType
    nullable: bool = True
    default_value: Optional[str] = None
    max_length: Optional[int] = None
    precision: Optional[int] = None  # Para DECIMAL
    scale: Optional[int] = None  # Para DECIMAL
    is_autoincrement: bool = False
    comment: Optional[str] = None
    original_type: Optional[str] = None  # Tipo original del motor (ej: "INT(11)")

    def __hash__(self) -> int:
        return hash(self.name)

    def __eq__(self, other: Any) -> bool:
        if not isinstance(other, Column):
            return False
        return self.name == other.name


@dataclass
class PrimaryKey:
    """Representa una clave primaria."""

    name: str
    columns: List[str] = field(default_factory=list)
    comment: Optional[str] = None


@dataclass
class ForeignKey:
    """Representa una clave foránea (relación entre tablas)."""

    name: str
    local_columns: List[str]
    referenced_table: str
    referenced_schema: Optional[str] = None
    referenced_columns: List[str] = field(default_factory=list)
    on_delete: Optional[str] = None  # CASCADE, SET NULL, RESTRICT, etc
    on_update: Optional[str] = None
    comment: Optional[str] = None

    def __hash__(self) -> int:
        return hash((self.name, tuple(self.local_columns), self.referenced_table))


@dataclass
class Index:
    """Representa un índice de tabla."""

    name: str
    columns: List[str]
    is_unique: bool = False
    is_primary: bool = False
    comment: Optional[str] = None


@dataclass
class Constraint:
    """Representa un constraint genérico (UNIQUE, CHECK, etc)."""

    name: str
    type: str  # UNIQUE, CHECK, DEFAULT, etc
    definition: Optional[str] = None
    columns: List[str] = field(default_factory=list)
    comment: Optional[str] = None


@dataclass
class Table:
    """Representa una tabla de base de datos."""

    name: str
    schema: str
    columns: List[Column] = field(default_factory=list)
    primary_key: Optional[PrimaryKey] = None
    foreign_keys: List[ForeignKey] = field(default_factory=list)
    indexes: List[Index] = field(default_factory=list)
    constraints: List[Constraint] = field(default_factory=list)
    comment: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    row_count: Optional[int] = None

    def __hash__(self) -> int:
        return hash((self.name, self.schema))

    def get_column(self, name: str) -> Optional[Column]:
        """Busca una columna por nombre."""
        for col in self.columns:
            if col.name == name:
                return col
        return None

    @property
    def fully_qualified_name(self) -> str:
        """Retorna el nombre completamente cualificado."""
        return f"{self.schema}.{self.name}"


@dataclass
class View:
    """Representa una vista de base de datos."""

    name: str
    schema: str
    columns: List[Column] = field(default_factory=list)
    definition: Optional[str] = None
    comment: Optional[str] = None
    created_at: Optional[datetime] = None

    def __hash__(self) -> int:
        return hash((self.name, self.schema))

    @property
    def fully_qualified_name(self) -> str:
        return f"{self.schema}.{self.name}"


@dataclass
class Procedure:
    """Representa un stored procedure."""

    name: str
    schema: str
    definition: Optional[str] = None
    parameters: Dict[str, str] = field(default_factory=dict)  # param_name: param_type
    comment: Optional[str] = None
    created_at: Optional[datetime] = None

    def __hash__(self) -> int:
        return hash((self.name, self.schema))

    @property
    def fully_qualified_name(self) -> str:
        return f"{self.schema}.{self.name}"


@dataclass
class Function:
    """Representa una función de base de datos."""

    name: str
    schema: str
    return_type: Optional[str] = None
    definition: Optional[str] = None
    parameters: Dict[str, str] = field(default_factory=dict)  # param_name: param_type
    comment: Optional[str] = None
    created_at: Optional[datetime] = None

    def __hash__(self) -> int:
        return hash((self.name, self.schema))

    @property
    def fully_qualified_name(self) -> str:
        return f"{self.schema}.{self.name}"


@dataclass
class Relation:
    """Representa una relación (conexión) entre dos tablas."""

    name: str
    source_table: str
    source_schema: str
    target_table: str
    target_schema: str
    foreign_key: ForeignKey
    cardinality: str = "1:N"  # 1:1, 1:N, N:N
    type: str = "FOREIGN_KEY"  # FOREIGN_KEY, VIEW_DEPENDENCY, etc

    @property
    def source_fully_qualified(self) -> str:
        return f"{self.source_schema}.{self.source_table}"

    @property
    def target_fully_qualified(self) -> str:
        return f"{self.target_schema}.{self.target_table}"


@dataclass
class Schema:
    """Representa un esquema (database en MySQL)."""

    name: str
    tables: List[Table] = field(default_factory=list)
    views: List[View] = field(default_factory=list)
    procedures: List[Procedure] = field(default_factory=list)
    functions: List[Function] = field(default_factory=list)
    comment: Optional[str] = None
    created_at: Optional[datetime] = None
    charset: Optional[str] = None
    collation: Optional[str] = None

    def get_table(self, name: str) -> Optional[Table]:
        """Busca una tabla por nombre."""
        for table in self.tables:
            if table.name == name:
                return table
        return None

    def get_view(self, name: str) -> Optional[View]:
        """Busca una vista por nombre."""
        for view in self.views:
            if view.name == name:
                return view
        return None


@dataclass
class Database:
    """Representa una base de datos completa."""

    name: str
    schemas: List[Schema] = field(default_factory=list)
    relations: List[Relation] = field(default_factory=list)
    motor: str = "UNKNOWN"  # MySQL, PostgreSQL, etc
    version: Optional[str] = None
    charset: Optional[str] = None
    collation: Optional[str] = None
    analyzed_at: Optional[datetime] = None
    analysis_duration_ms: Optional[int] = None

    def get_schema(self, name: str) -> Optional[Schema]:
        """Busca un esquema por nombre."""
        for schema in self.schemas:
            if schema.name == name:
                return schema
        return None

    @property
    def table_count(self) -> int:
        """Conteo total de tablas."""
        return sum(len(schema.tables) for schema in self.schemas)

    @property
    def view_count(self) -> int:
        """Conteo total de vistas."""
        return sum(len(schema.views) for schema in self.schemas)

    @property
    def procedure_count(self) -> int:
        """Conteo total de procedimientos."""
        return sum(len(schema.procedures) for schema in self.schemas)

    @property
    def function_count(self) -> int:
        """Conteo total de funciones."""
        return sum(len(schema.functions) for schema in self.schemas)

    def all_tables(self) -> List[Table]:
        """Retorna todas las tablas de todos los esquemas."""
        return [table for schema in self.schemas for table in schema.tables]

    def all_views(self) -> List[View]:
        """Retorna todas las vistas."""
        return [view for schema in self.schemas for view in schema.views]
