"""Tests para exportadores."""

import pytest
from pathlib import Path

from dbmanager.core.domain import (
    Database,
    Schema,
    Table,
    Column,
    ColumnType,
)
from dbmanager.exporters.markdown import MarkdownExporter
from dbmanager.exporters.json_exporter import JSONExporter


@pytest.fixture
def sample_database():
    """Crea una base de datos de prueba."""
    table = Table(
        name="users",
        schema="mydb",
        columns=[
            Column(name="id", column_type=ColumnType.INTEGER, nullable=False),
            Column(name="email", column_type=ColumnType.VARCHAR, max_length=255),
            Column(name="created_at", column_type=ColumnType.DATETIME),
        ],
    )

    schema = Schema(name="mydb", tables=[table])

    db = Database(
        name="testdb",
        schemas=[schema],
        motor="MySQL",
        version="8.0.33",
    )

    return db


class TestMarkdownExporter:
    """Tests para Markdown exporter."""

    def test_exporter_initialization(self):
        """Inicializa exporter."""
        exporter = MarkdownExporter()
        assert exporter.get_format_name() == "Markdown"

    def test_exporter_with_definitions(self):
        """Exporter puede incluir definiciones."""
        exporter = MarkdownExporter(include_definitions=True)
        assert exporter.include_definitions is True

    def test_export_creates_file(self, sample_database, tmp_path):
        """Exporta a archivo."""
        output_path = tmp_path / "database.md"
        exporter = MarkdownExporter()

        exporter.export(sample_database, str(output_path))

        assert output_path.exists()
        assert output_path.stat().st_size > 0

    def test_export_contains_required_sections(self, sample_database, tmp_path):
        """Markdown contiene secciones requeridas."""
        output_path = tmp_path / "database.md"
        exporter = MarkdownExporter()

        exporter.export(sample_database, str(output_path))

        content = output_path.read_text()

        # Verificar secciones clave
        assert "Documentación de Base de Datos" in content
        assert "testdb" in content
        assert "users" in content
        assert "id" in content
        assert "email" in content

    def test_header_generation(self, sample_database):
        """Genera header correcto."""
        exporter = MarkdownExporter()
        header = exporter._generate_header(sample_database)

        assert "testdb" in header
        assert "MySQL" in header


class TestJSONExporter:
    """Tests para JSON exporter."""

    def test_exporter_initialization(self):
        """Inicializa exporter."""
        exporter = JSONExporter()
        assert exporter.get_format_name() == "JSON"

    def test_export_creates_file(self, sample_database, tmp_path):
        """Exporta a archivo JSON."""
        output_path = tmp_path / "database.json"
        exporter = JSONExporter()

        exporter.export(sample_database, str(output_path))

        assert output_path.exists()
        assert output_path.stat().st_size > 0

    def test_export_valid_json(self, sample_database, tmp_path):
        """JSON exportado es válido."""
        import json

        output_path = tmp_path / "database.json"
        exporter = JSONExporter()

        exporter.export(sample_database, str(output_path))

        # Debe parsear sin error
        data = json.loads(output_path.read_text())

        assert "metadata" in data
        assert "statistics" in data
        assert "schemas" in data

    def test_json_contains_tables(self, sample_database, tmp_path):
        """JSON contiene información de tablas."""
        import json

        output_path = tmp_path / "database.json"
        exporter = JSONExporter()

        exporter.export(sample_database, str(output_path))

        data = json.loads(output_path.read_text())

        assert data["statistics"]["tables"] == 1
        assert len(data["schemas"]) == 1
        assert data["schemas"][0]["name"] == "mydb"
        assert len(data["schemas"][0]["tables"]) == 1
        assert data["schemas"][0]["tables"][0]["name"] == "users"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
