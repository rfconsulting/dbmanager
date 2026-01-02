"""Base para exportadores de documentación."""

from abc import ABC, abstractmethod
from dbmanager.core.domain import Database


class DocumentExporter(ABC):
    """Interfaz base para exportadores."""

    @abstractmethod
    def export(self, database: Database, output_path: str) -> None:
        """
        Exporta la documentación de la base de datos.

        Args:
            database: Base de datos analizada
            output_path: Ruta de salida

        Raises:
            ExportException: Si falla la exportación
        """
        pass

    @abstractmethod
    def get_format_name(self) -> str:
        """Retorna el nombre del formato."""
        pass
