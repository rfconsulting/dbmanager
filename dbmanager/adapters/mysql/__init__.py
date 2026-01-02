"""MySQL Adapter: Introspección de MySQL 5.7+ y MariaDB."""

from typing import List, Dict, Optional, Any
from datetime import datetime
import mysql.connector
from mysql.connector import MySQLConnection, Error as MySQLError

from dbmanager.core.exceptions import ConnectionException, InspectionException
from dbmanager.core.domain import (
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
from dbmanager.adapters.base import DatabaseInspector


class MySQLInspector(DatabaseInspector):
    """
    Inspecciona bases de datos MySQL 5.7+ y MariaDB.

    Estrategia:
    1. Extrae información de INFORMATION_SCHEMA
    2. Traduce tipos de datos nativos al modelo neutral
    3. Construye relaciones y dependencias
    4. Retorna modelo de dominio completo
    """

    def __init__(
        self,
        host: str,
        user: str,
        password: str,
        database: str,
        port: int = 3306,
        charset: str = "utf8mb4",
    ):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.port = port
        self.charset = charset
        self.connection: Optional[MySQLConnection] = None

    def connect(self) -> None:
        """Establece conexión con MySQL."""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port,
                charset=self.charset,
                autocommit=True,
            )
        except MySQLError as e:
            raise ConnectionException(
                f"No se pudo conectar a MySQL ({self.host}:{self.port}): {str(e)}"
            ) from e

    def disconnect(self) -> None:
        """Cierra la conexión."""
        if self.connection and self.connection.is_connected():
            self.connection.close()

    def test_connection(self) -> bool:
        """Verifica que la conexión es válida."""
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()
            cursor = self.connection.cursor()
            cursor.execute("SELECT 1")
            cursor.fetchone()
            cursor.close()
            return True
        except Exception:
            return False

    def inspect(self) -> Database:
        """Inspecciona la base de datos completa."""
        if not self.test_connection():
            raise ConnectionException("No hay conexión con la base de datos")

        try:
            start_time = datetime.now()

            # Obtener información del motor
            motor_name = self.get_motor_name()
            motor_version = self.get_motor_version()

            # Obtener información de la base de datos
            db_charset, db_collation = self._get_database_charset_collation()

            # Extraer esquemas (databases)
            schemas = self._extract_schemas()

            # Construir relaciones entre tablas
            relations = self._build_relations(schemas)

            duration_ms = int((datetime.now() - start_time).total_seconds() * 1000)

            return Database(
                name=self.database,
                schemas=schemas,
                relations=relations,
                motor=motor_name,
                version=motor_version,
                charset=db_charset,
                collation=db_collation,
                analyzed_at=datetime.now(),
                analysis_duration_ms=duration_ms,
            )

        except Exception as e:
            raise InspectionException(f"Error durante introspección: {str(e)}") from e
        finally:
            self.disconnect()

    def get_motor_name(self) -> str:
        """Retorna el nombre del motor."""
        if not self.test_connection():
            return "UNKNOWN"

        cursor = self.connection.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()[0]
        cursor.close()

        if "MariaDB" in version:
            return "MariaDB"
        return "MySQL"

    def get_motor_version(self) -> str:
        """Retorna la versión del motor."""
        if not self.test_connection():
            return "UNKNOWN"

        cursor = self.connection.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()[0]
        cursor.close()
        return version

    def _get_database_charset_collation(self) -> tuple[str, str]:
        """Obtiene charset y collation de la base de datos."""
        cursor = self.connection.cursor(dictionary=True)
        cursor.execute(
            f"SELECT DEFAULT_CHARACTER_SET_NAME, DEFAULT_COLLATION_NAME "
            f"FROM INFORMATION_SCHEMA.SCHEMATA WHERE SCHEMA_NAME = %s",
            (self.database,),
        )
        result = cursor.fetchone()
        cursor.close()

        if result:
            return result["DEFAULT_CHARACTER_SET_NAME"], result["DEFAULT_COLLATION_NAME"]
        return "utf8mb4", "utf8mb4_unicode_ci"

    def _extract_schemas(self) -> List[Schema]:
        """Extrae todos los esquemas (databases)."""
        schemas = []

        # En MySQL, un database es un schema
        schema = Schema(name=self.database)

        # Extraer tablas
        schema.tables = self._extract_tables()

        # Extraer vistas
        schema.views = self._extract_views()

        # Extraer procedimientos
        schema.procedures = self._extract_procedures()

        # Extraer funciones
        schema.functions = self._extract_functions()

        # Obtener charset/collation del schema
        charset, collation = self._get_database_charset_collation()
        schema.charset = charset
        schema.collation = collation
        schema.created_at = datetime.now()

        schemas.append(schema)
        return schemas

    def _extract_tables(self) -> List[Table]:
        """Extrae todas las tablas."""
        tables = []
        cursor = self.connection.cursor(dictionary=True)

        # Obtener lista de tablas (columnas básicas que existen en todas las versiones)
        cursor.execute(
            f"SELECT TABLE_NAME "
            f"FROM INFORMATION_SCHEMA.TABLES "
            f"WHERE TABLE_SCHEMA = %s AND TABLE_TYPE = 'BASE TABLE'",
            (self.database,),
        )

        table_rows = cursor.fetchall()

        for table_row in table_rows:
            table_name = table_row["TABLE_NAME"]
            table = Table(
                name=table_name,
                schema=self.database,
                comment=None,
                created_at=None,
                updated_at=None,
                row_count=None,
            )

            # Extraer columnas
            table.columns = self._extract_columns(table_name)

            # Extraer clave primaria
            table.primary_key = self._extract_primary_key(table_name)

            # Extraer claves foráneas
            table.foreign_keys = self._extract_foreign_keys(table_name)

            # Extraer índices
            table.indexes = self._extract_indexes(table_name)

            # Extraer constraints
            table.constraints = self._extract_constraints(table_name)

            tables.append(table)

        cursor.close()
        return tables

    def _extract_columns(self, table_name: str) -> List[Column]:
        """Extrae las columnas de una tabla."""
        columns = []
        cursor = self.connection.cursor(dictionary=True)

        cursor.execute(
            f"SELECT COLUMN_NAME, COLUMN_TYPE, IS_NULLABLE, COLUMN_DEFAULT, "
            f"CHARACTER_MAXIMUM_LENGTH, NUMERIC_PRECISION, NUMERIC_SCALE, "
            f"EXTRA, COLUMN_COMMENT "
            f"FROM INFORMATION_SCHEMA.COLUMNS "
            f"WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s "
            f"ORDER BY ORDINAL_POSITION",
            (self.database, table_name),
        )

        column_rows = cursor.fetchall()

        for col_row in column_rows:
            original_type = col_row["COLUMN_TYPE"]
            column_type = self._map_column_type(original_type)

            column = Column(
                name=col_row["COLUMN_NAME"],
                column_type=column_type,
                nullable=col_row["IS_NULLABLE"] == "YES",
                default_value=col_row.get("COLUMN_DEFAULT"),
                max_length=col_row.get("CHARACTER_MAXIMUM_LENGTH"),
                precision=col_row.get("NUMERIC_PRECISION"),
                scale=col_row.get("NUMERIC_SCALE"),
                is_autoincrement="auto_increment" in (col_row.get("EXTRA") or "").lower(),
                comment=col_row.get("COLUMN_COMMENT"),
                original_type=original_type,
            )
            columns.append(column)

        cursor.close()
        return columns

    def _extract_primary_key(self, table_name: str) -> Optional[PrimaryKey]:
        """Extrae la clave primaria de una tabla."""
        cursor = self.connection.cursor(dictionary=True)

        cursor.execute(
            f"SELECT CONSTRAINT_NAME, COLUMN_NAME "
            f"FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE "
            f"WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s "
            f"AND CONSTRAINT_NAME = 'PRIMARY' "
            f"ORDER BY ORDINAL_POSITION",
            (self.database, table_name),
        )

        rows = cursor.fetchall()
        cursor.close()

        if not rows:
            return None

        columns = [row["COLUMN_NAME"] for row in rows]
        return PrimaryKey(name="PRIMARY", columns=columns)

    def _extract_foreign_keys(self, table_name: str) -> List[ForeignKey]:
        """Extrae las claves foráneas de una tabla."""
        foreign_keys = []
        cursor = self.connection.cursor(dictionary=True)

        # Obtener las claves foráneas desde KEY_COLUMN_USAGE
        cursor.execute(
            f"SELECT CONSTRAINT_NAME, COLUMN_NAME, REFERENCED_TABLE_NAME, "
            f"REFERENCED_COLUMN_NAME "
            f"FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE "
            f"WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s "
            f"AND REFERENCED_TABLE_NAME IS NOT NULL "
            f"ORDER BY CONSTRAINT_NAME, ORDINAL_POSITION",
            (self.database, table_name),
        )

        rows = cursor.fetchall()

        # Obtener las reglas de actualización/borrado desde REFERENTIAL_CONSTRAINTS
        cursor.execute(
            f"SELECT CONSTRAINT_NAME, DELETE_RULE, UPDATE_RULE "
            f"FROM INFORMATION_SCHEMA.REFERENTIAL_CONSTRAINTS "
            f"WHERE CONSTRAINT_SCHEMA = %s "
            f"AND TABLE_NAME = %s",
            (self.database, table_name),
        )
        
        rules = {row["CONSTRAINT_NAME"]: row for row in cursor.fetchall()}

        # Agrupar por CONSTRAINT_NAME
        fk_dict: Dict[str, Dict[str, Any]] = {}
        for row in rows:
            fk_name = row["CONSTRAINT_NAME"]
            if fk_name not in fk_dict:
                rule = rules.get(fk_name, {})
                fk_dict[fk_name] = {
                    "local_columns": [],
                    "referenced_columns": [],
                    "referenced_table": row["REFERENCED_TABLE_NAME"],
                    "on_delete": rule.get("DELETE_RULE", "RESTRICT"),
                    "on_update": rule.get("UPDATE_RULE", "RESTRICT"),
                }
            fk_dict[fk_name]["local_columns"].append(row["COLUMN_NAME"])
            fk_dict[fk_name]["referenced_columns"].append(
                row["REFERENCED_COLUMN_NAME"]
            )

        for fk_name, fk_info in fk_dict.items():
            fk = ForeignKey(
                name=fk_name,
                local_columns=fk_info["local_columns"],
                referenced_table=fk_info["referenced_table"],
                referenced_schema=self.database,
                referenced_columns=fk_info["referenced_columns"],
                on_delete=fk_info["on_delete"],
                on_update=fk_info["on_update"],
            )
            foreign_keys.append(fk)

        cursor.close()
        return foreign_keys

    def _extract_indexes(self, table_name: str) -> List[Index]:
        """Extrae los índices de una tabla."""
        indexes = []
        cursor = self.connection.cursor(dictionary=True)

        cursor.execute(
            f"SELECT INDEX_NAME, COLUMN_NAME, NON_UNIQUE "
            f"FROM INFORMATION_SCHEMA.STATISTICS "
            f"WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s "
            f"AND INDEX_NAME != 'PRIMARY' "
            f"ORDER BY INDEX_NAME, SEQ_IN_INDEX",
            (self.database, table_name),
        )

        rows = cursor.fetchall()

        # Agrupar por INDEX_NAME
        index_dict: Dict[str, Dict[str, Any]] = {}
        for row in rows:
            index_name = row["INDEX_NAME"]
            if index_name not in index_dict:
                index_dict[index_name] = {
                    "columns": [],
                    "is_unique": row["NON_UNIQUE"] == 0,
                }
            index_dict[index_name]["columns"].append(row["COLUMN_NAME"])

        for index_name, index_info in index_dict.items():
            index = Index(
                name=index_name,
                columns=index_info["columns"],
                is_unique=index_info["is_unique"],
            )
            indexes.append(index)

        cursor.close()
        return indexes

    def _extract_constraints(self, table_name: str) -> List[Constraint]:
        """Extrae los constraints de una tabla."""
        constraints = []
        # Por ahora, solo extraemos UNIQUE constraints
        # CHECK constraints varían en sintaxis entre MySQL versions
        cursor = self.connection.cursor(dictionary=True)

        cursor.execute(
            f"SELECT INDEX_NAME, COLUMN_NAME "
            f"FROM INFORMATION_SCHEMA.STATISTICS "
            f"WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s "
            f"AND NON_UNIQUE = 0 AND INDEX_NAME != 'PRIMARY'",
            (self.database, table_name),
        )

        rows = cursor.fetchall()
        cursor.close()

        # Agrupar únicos
        unique_dict: Dict[str, List[str]] = {}
        for row in rows:
            index_name = row["INDEX_NAME"]
            if index_name not in unique_dict:
                unique_dict[index_name] = []
            unique_dict[index_name].append(row["COLUMN_NAME"])

        for constraint_name, columns in unique_dict.items():
            constraint = Constraint(
                name=constraint_name,
                type="UNIQUE",
                columns=columns,
            )
            constraints.append(constraint)

        return constraints

    def _extract_views(self) -> List[View]:
        """Extrae todas las vistas."""
        views = []
        cursor = self.connection.cursor(dictionary=True)

        cursor.execute(
            f"SELECT TABLE_NAME, VIEW_DEFINITION "
            f"FROM INFORMATION_SCHEMA.VIEWS "
            f"WHERE TABLE_SCHEMA = %s",
            (self.database,),
        )

        view_rows = cursor.fetchall()

        for view_row in view_rows:
            view = View(
                name=view_row["TABLE_NAME"],
                schema=self.database,
                definition=view_row.get("VIEW_DEFINITION"),
                comment=None,
                created_at=None,
            )
            views.append(view)

        cursor.close()
        return views

    def _extract_procedures(self) -> List[Procedure]:
        """Extrae todos los procedimientos."""
        procedures = []
        cursor = self.connection.cursor(dictionary=True)

        cursor.execute(
            f"SELECT ROUTINE_NAME, ROUTINE_DEFINITION, ROUTINE_COMMENT, CREATED "
            f"FROM INFORMATION_SCHEMA.ROUTINES "
            f"WHERE ROUTINE_SCHEMA = %s AND ROUTINE_TYPE = 'PROCEDURE'",
            (self.database,),
        )

        proc_rows = cursor.fetchall()

        for proc_row in proc_rows:
            procedure = Procedure(
                name=proc_row["ROUTINE_NAME"],
                schema=self.database,
                definition=proc_row.get("ROUTINE_DEFINITION"),
                comment=proc_row.get("ROUTINE_COMMENT"),
                created_at=proc_row.get("CREATED"),
            )
            procedures.append(procedure)

        cursor.close()
        return procedures

    def _extract_functions(self) -> List[Function]:
        """Extrae todas las funciones."""
        functions = []
        cursor = self.connection.cursor(dictionary=True)

        cursor.execute(
            f"SELECT ROUTINE_NAME, ROUTINE_DEFINITION, ROUTINE_COMMENT, CREATED, "
            f"DTD_IDENTIFIER "
            f"FROM INFORMATION_SCHEMA.ROUTINES "
            f"WHERE ROUTINE_SCHEMA = %s AND ROUTINE_TYPE = 'FUNCTION'",
            (self.database,),
        )

        func_rows = cursor.fetchall()

        for func_row in func_rows:
            function = Function(
                name=func_row["ROUTINE_NAME"],
                schema=self.database,
                return_type=func_row.get("DTD_IDENTIFIER"),
                definition=func_row.get("ROUTINE_DEFINITION"),
                comment=func_row.get("ROUTINE_COMMENT"),
                created_at=func_row.get("CREATED"),
            )
            functions.append(function)

        cursor.close()
        return functions

    def _build_relations(self, schemas: List[Schema]) -> List[Relation]:
        """Construye las relaciones entre tablas."""
        relations = []

        for schema in schemas:
            for table in schema.tables:
                for fk in table.foreign_keys:
                    relation = Relation(
                        name=fk.name,
                        source_table=table.name,
                        source_schema=schema.name,
                        target_table=fk.referenced_table,
                        target_schema=fk.referenced_schema or schema.name,
                        foreign_key=fk,
                        cardinality="1:N",
                        type="FOREIGN_KEY",
                    )
                    relations.append(relation)

        return relations

    @staticmethod
    def _map_column_type(mysql_type: str) -> ColumnType:
        """Mapea un tipo MySQL nativo al tipo neutral."""
        mysql_type_lower = mysql_type.lower()

        # Numéricos
        if mysql_type_lower.startswith("int"):
            return ColumnType.INTEGER
        if mysql_type_lower.startswith("bigint"):
            return ColumnType.BIGINT
        if mysql_type_lower.startswith("decimal") or mysql_type_lower.startswith(
            "numeric"
        ):
            return ColumnType.DECIMAL
        if mysql_type_lower.startswith("float"):
            return ColumnType.FLOAT
        if mysql_type_lower.startswith("double"):
            return ColumnType.FLOAT

        # Cadenas
        if mysql_type_lower.startswith("varchar"):
            return ColumnType.VARCHAR
        if mysql_type_lower.startswith("char"):
            return ColumnType.CHAR
        if mysql_type_lower == "text":
            return ColumnType.TEXT
        if mysql_type_lower.startswith("longtext"):
            return ColumnType.LONGTEXT

        # Temporales
        if mysql_type_lower == "date":
            return ColumnType.DATE
        if mysql_type_lower == "datetime":
            return ColumnType.DATETIME
        if mysql_type_lower == "timestamp":
            return ColumnType.TIMESTAMP
        if mysql_type_lower == "time":
            return ColumnType.TIME

        # Booleano
        if mysql_type_lower == "tinyint(1)":
            return ColumnType.BOOLEAN

        # JSON
        if mysql_type_lower == "json":
            return ColumnType.JSON

        # Binarios
        if mysql_type_lower.startswith("blob"):
            return ColumnType.BLOB
        if mysql_type_lower == "binary":
            return ColumnType.BINARY

        # Especiales
        if mysql_type_lower.startswith("enum"):
            return ColumnType.ENUM
        if mysql_type_lower.startswith("set"):
            return ColumnType.SET

        return ColumnType.UNKNOWN
