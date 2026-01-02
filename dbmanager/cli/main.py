"""
CLI: Interfaz de línea de comandos profesional para DBManager.

Proporciona:
- Gestión de conexiones
- Análisis de bases de datos
- Exportación de documentación
- Análisis de dependencias
"""

from typing import Optional
import sys
from pathlib import Path

import typer
from rich.console import Console
from rich.table import Table
from rich.syntax import Syntax
from rich.progress import Progress, SpinnerColumn, TextColumn

from dbmanager.adapters.mysql import MySQLInspector
from dbmanager.services.analyzer import (
    DatabaseAnalyzer,
    RelationshipBuilder,
    DependencyDetector,
)
from dbmanager.exporters.markdown import MarkdownExporter
from dbmanager.exporters.json_exporter import JSONExporter
from dbmanager.core.exceptions import DBManagerException

app = typer.Typer(
    help="DBManager: Documentación automática de bases de datos"
)
console = Console()


@app.command()
def analyze(
    host: str = typer.Option("localhost", help="Host del servidor MySQL"),
    user: str = typer.Option("root", help="Usuario de MySQL"),
    password: str = typer.Option(
        ..., prompt=True, hide_input=True, help="Contraseña de MySQL"
    ),
    database: str = typer.Option(..., help="Nombre de la base de datos"),
    port: int = typer.Option(3306, help="Puerto de MySQL"),
    format: str = typer.Option(
        "markdown",
        help="Formato de exportación: markdown, json",
    ),
    output: Optional[str] = typer.Option(
        None,
        help="Ruta de salida (default: ./output/database_name.format)",
    ),
    include_definitions: bool = typer.Option(
        False,
        help="Incluir definiciones de vistas/procedimientos en Markdown",
    ),
) -> None:
    """
    Analiza una base de datos MySQL y genera documentación.

    Ejemplo:
        dbmanager analyze --database mydb --user root --output ./docs
    """
    try:
        # Validar formato
        if format not in ["markdown", "json"]:
            console.print("[red]✗[/red] Formato inválido. Use: markdown, json")
            raise typer.Exit(1)

        # Determinar ruta de salida
        if not output:
            ext = "md" if format == "markdown" else "json"
            output = f"./output/{database}.{ext}"

        output_path = Path(output)

        console.print(f"\n[cyan]📊 DBManager - Database Documentation[/cyan]\n")
        console.print(f"Host: {host}:{port}")
        console.print(f"Database: {database}")
        console.print(f"Output: {output_path}\n")

        # Conectar e inspeccionar
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            # Introspección
            progress.add_task("Conectando a base de datos...", total=None)
            inspector = MySQLInspector(
                host=host,
                user=user,
                password=password,
                database=database,
                port=port,
            )
            inspector.connect()

            # Análisis
            progress.add_task("Analizando estructura...", total=None)
            analyzer = DatabaseAnalyzer(inspector)
            db_model = analyzer.analyze()

            # Exportación
            progress.add_task("Generando documentación...", total=None)
            if format == "markdown":
                exporter = MarkdownExporter(
                    include_definitions=include_definitions
                )
            else:
                exporter = JSONExporter()

            exporter.export(db_model, str(output_path))

        # Mostrar resultados
        console.print("\n[green]✓[/green] Análisis completado exitosamente!\n")

        table = Table(title="Estadísticas")
        table.add_column("Métrica", style="cyan")
        table.add_column("Cantidad", style="magenta")

        table.add_row("Esquemas", str(len(db_model.schemas)))
        table.add_row("Tablas", str(db_model.table_count))
        table.add_row("Vistas", str(db_model.view_count))
        table.add_row("Procedimientos", str(db_model.procedure_count))
        table.add_row("Funciones", str(db_model.function_count))
        table.add_row("Relaciones", str(len(db_model.relations)))
        table.add_row(
            "Duración análisis",
            f"{db_model.analysis_duration_ms}ms",
        )

        console.print(table)
        console.print(
            f"\n[yellow]📄[/yellow] Documentación guardada en: {output_path}\n"
        )

    except DBManagerException as e:
        console.print(f"\n[red]✗ Error:[/red] {str(e)}\n")
        raise typer.Exit(1)
    except Exception as e:
        console.print(f"\n[red]✗ Error inesperado:[/red] {str(e)}\n")
        raise typer.Exit(1)


@app.command()
def dependencies(
    host: str = typer.Option("localhost", help="Host del servidor MySQL"),
    user: str = typer.Option("root", help="Usuario de MySQL"),
    password: str = typer.Option(
        ..., prompt=True, hide_input=True, help="Contraseña de MySQL"
    ),
    database: str = typer.Option(..., help="Nombre de la base de datos"),
    table: str = typer.Option(..., help="Tabla a analizar"),
    schema: str = typer.Option("", help="Esquema (default: database name)"),
    port: int = typer.Option(3306, help="Puerto de MySQL"),
) -> None:
    """
    Analiza las dependencias de una tabla.

    Ejemplo:
        dbmanager dependencies --database mydb --table users
    """
    try:
        if not schema:
            schema = database

        console.print(f"\n[cyan]🔗 Análisis de Dependencias[/cyan]\n")
        console.print(f"Tabla: {schema}.{table}\n")

        # Inspeccionar
        inspector = MySQLInspector(
            host=host,
            user=user,
            password=password,
            database=database,
            port=port,
        )

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            progress.add_task("Analizando dependencias...", total=None)

            analyzer = DatabaseAnalyzer(inspector)
            db_model = analyzer.analyze()

            inspector.disconnect()

        # Análisis de impacto
        detector = DependencyDetector(db_model)
        impact = detector.get_impact_analysis(table, schema)

        console.print(f"Impacto: [yellow]{impact['impact_level']}[/yellow]\n")

        if impact["tables_that_reference"]:
            console.print("[cyan]Tablas que referencian:[/cyan]")
            for t in impact["tables_that_reference"]:
                console.print(f"  • {t}")

        if impact["tables_referenced"]:
            console.print("\n[cyan]Tablas referenciadas:[/cyan]")
            for t in impact["tables_referenced"]:
                console.print(f"  • {t}")

        console.print()

    except DBManagerException as e:
        console.print(f"\n[red]✗ Error:[/red] {str(e)}\n")
        raise typer.Exit(1)


@app.command()
def circular(
    host: str = typer.Option("localhost", help="Host del servidor MySQL"),
    user: str = typer.Option("root", help="Usuario de MySQL"),
    password: str = typer.Option(
        ..., prompt=True, hide_input=True, help="Contraseña de MySQL"
    ),
    database: str = typer.Option(..., help="Nombre de la base de datos"),
    port: int = typer.Option(3306, help="Puerto de MySQL"),
) -> None:
    """
    Detecta referencias circulares entre tablas.

    Ejemplo:
        dbmanager circular --database mydb
    """
    try:
        console.print(f"\n[cyan]🔄 Detección de Dependencias Circulares[/cyan]\n")

        inspector = MySQLInspector(
            host=host,
            user=user,
            password=password,
            database=database,
            port=port,
        )

        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            progress.add_task("Buscando referencias circulares...", total=None)

            analyzer = DatabaseAnalyzer(inspector)
            db_model = analyzer.analyze()

            inspector.disconnect()

        detector = DependencyDetector(db_model)
        circular_deps = detector.detect_circular_dependencies()

        if circular_deps:
            console.print(
                f"[yellow]⚠ Se encontraron {len(circular_deps)} dependencias "
                f"circulares:[/yellow]\n"
            )
            for table1, table2 in circular_deps:
                console.print(f"  • {table1} ↔ {table2}")
        else:
            console.print("[green]✓ No se detectaron dependencias circulares[/green]")

        console.print()

    except DBManagerException as e:
        console.print(f"\n[red]✗ Error:[/red] {str(e)}\n")
        raise typer.Exit(1)


@app.command()
def test(
    host: str = typer.Option("localhost", help="Host del servidor MySQL"),
    user: str = typer.Option("root", help="Usuario de MySQL"),
    password: str = typer.Option(
        ..., prompt=True, hide_input=True, help="Contraseña de MySQL"
    ),
    database: str = typer.Option(..., help="Nombre de la base de datos"),
    port: int = typer.Option(3306, help="Puerto de MySQL"),
) -> None:
    """
    Prueba la conexión con la base de datos.

    Ejemplo:
        dbmanager test --database mydb
    """
    try:
        console.print(f"\n[cyan]🧪 Prueba de Conexión[/cyan]\n")
        console.print(f"Servidor: {host}:{port}")
        console.print(f"Base de datos: {database}\n")

        inspector = MySQLInspector(
            host=host,
            user=user,
            password=password,
            database=database,
            port=port,
        )

        if inspector.test_connection():
            motor = inspector.get_motor_name()
            version = inspector.get_motor_version()
            console.print(f"[green]✓ Conexión exitosa[/green]")
            console.print(f"Motor: {motor} {version}")
            inspector.disconnect()
        else:
            console.print("[red]✗ No se pudo establecer conexión[/red]")
            raise typer.Exit(1)

        console.print()

    except DBManagerException as e:
        console.print(f"\n[red]✗ Error:[/red] {str(e)}\n")
        raise typer.Exit(1)


@app.command()
def version() -> None:
    """Muestra la versión de DBManager."""
    console.print("[cyan]DBManager[/cyan] v0.1.0")
    console.print("Database Documentation Platform\n")


def main():
    """Punto de entrada del CLI."""
    app()


if __name__ == "__main__":
    main()
