#!/usr/bin/env python
"""
Script para ejecutar DBManager usando variables del archivo .env
Genera automáticamente Markdown Y JSON en una sola ejecución.
"""

import os
import sys
from pathlib import Path

# Cargar variables de entorno desde .env
from dotenv import load_dotenv
import typer

# Cargar .env
env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)

# Importar la CLI
from dbmanager.cli.main import app


def run_with_env():
    """
    Ejecuta el análisis usando variables del .env y genera ambos formatos
    """
    # Obtener variables
    host = os.getenv("MYSQL_HOST", "localhost")
    port = int(os.getenv("MYSQL_PORT", 3306))
    user = os.getenv("MYSQL_USER", "root")
    password = os.getenv("MYSQL_PASSWORD", "")
    database = os.getenv("MYSQL_DATABASE", "")
    output_dir = os.getenv("OUTPUT_DIR", "./output")
    include_definitions = os.getenv("INCLUDE_DEFINITIONS", "false").lower() == "true"

    if not password:
        print("❌ Error: MYSQL_PASSWORD no configurado en .env")
        sys.exit(1)

    if not database:
        print("❌ Error: MYSQL_DATABASE no configurado en .env")
        sys.exit(1)

    # Crear directorio de salida
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    print(f"\n🔍 Generando documentación (Markdown + JSON)...")
    print(f"   Host: {host}:{port}")
    print(f"   Usuario: {user}")
    print(f"   Base de datos: {database}")
    print(f"   Salida: {output_dir}\n")

    # GENERAR MARKDOWN
    print("📝 Generando Markdown...")
    md_file = Path(output_dir) / f"{database}.md"
    sys.argv = [
        "dbmanager",
        "analyze",
        "--host", host,
        "--port", str(port),
        "--user", user,
        "--password", password,
        "--database", database,
        "--format", "markdown",
        "--output", str(md_file),
    ]
    if include_definitions:
        sys.argv.append("--include-definitions")
    
    try:
        app()
    except SystemExit:
        pass  # Ignorar exit de typer
    
    # GENERAR JSON
    print("📊 Generando JSON...")
    json_file = Path(output_dir) / f"{database}.json"
    sys.argv = [
        "dbmanager",
        "analyze",
        "--host", host,
        "--port", str(port),
        "--user", user,
        "--password", password,
        "--database", database,
        "--format", "json",
        "--output", str(json_file),
    ]
    if include_definitions:
        sys.argv.append("--include-definitions")
    
    try:
        app()
    except SystemExit:
        pass  # Ignorar exit de typer

    print("\n[green]✓ Análisis completado![/green]")
    print(f"\n📄 Archivos generados:")
    print(f"   • Markdown: {md_file}")
    print(f"   • JSON:     {json_file}\n")


if __name__ == "__main__":
    try:
        run_with_env()
    except KeyboardInterrupt:
        print("\n\n⚠️  Análisis cancelado por el usuario")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
