"""Excepciones de dominio y aplicación."""


class DBManagerException(Exception):
    """Excepción base de DBManager."""

    pass


class ConnectionException(DBManagerException):
    """Error en conexión a base de datos."""

    pass


class InspectionException(DBManagerException):
    """Error durante introspección de base de datos."""

    pass


class ValidationException(DBManagerException):
    """Error de validación en entidades de dominio."""

    pass


class ExportException(DBManagerException):
    """Error durante exportación de documentación."""

    pass


class AdapterException(DBManagerException):
    """Error específico de adapter."""

    pass


class MotorNotSupportedException(DBManagerException):
    """Motor de base de datos no soportado."""

    pass
