"""Contrato base para inspectores de base de datos."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
from dbmanager.core.domain import Database


class DatabaseInspector(ABC):
    """
    Interfaz base para inspectores de base de datos.

    Cada motor (MySQL, PostgreSQL, SQL Server) debe implementar esta interfaz
    para extraer metadatos y traducirlos al modelo de dominio neutral.
    """

    @abstractmethod
    def connect(self) -> None:
        """Establece conexión con la base de datos."""
        pass

    @abstractmethod
    def disconnect(self) -> None:
        """Cierra la conexión."""
        pass

    @abstractmethod
    def test_connection(self) -> bool:
        """Verifica que la conexión es válida."""
        pass

    @abstractmethod
    def inspect(self) -> Database:
        """
        Inspecciona la base de datos completa y retorna el modelo de dominio.

        Returns:
            Database: Modelo completo de la base de datos analizada.

        Raises:
            InspectionException: Si falla la introspección.
        """
        pass

    @abstractmethod
    def get_motor_name(self) -> str:
        """Retorna el nombre del motor (ej: 'MySQL', 'PostgreSQL')."""
        pass

    @abstractmethod
    def get_motor_version(self) -> str:
        """Retorna la versión del motor."""
        pass
