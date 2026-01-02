"""Configuración de pytest."""

import pytest
import os
from pathlib import Path

# Agregar raíz del proyecto al path
PROJECT_ROOT = Path(__file__).parent.parent
pytest.main.globals = {"projectroot": PROJECT_ROOT}


@pytest.fixture(scope="session")
def project_root():
    """Retorna la raíz del proyecto."""
    return Path(__file__).parent.parent.parent


@pytest.fixture
def test_data_dir(project_root):
    """Directorio con datos de prueba."""
    data_dir = project_root / "tests" / "data"
    data_dir.mkdir(exist_ok=True)
    return data_dir


@pytest.fixture
def temp_output_dir(tmp_path):
    """Directorio temporal para outputs."""
    return tmp_path


def pytest_configure(config):
    """Configuración inicial de pytest."""
    # Marcar tests que requieren BD como 'integration'
    config.addinivalue_line(
        "markers",
        "integration: tests que requieren conexión a BD real"
    )
