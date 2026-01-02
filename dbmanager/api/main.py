"""
DBManager API Module - FastAPI-based REST interface.

Provides programmatic access to database analysis without CLI.
"""

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional, Dict, Any
import json

from dbmanager.adapters.mysql import MySQLInspector
from dbmanager.services.analyzer import DatabaseAnalyzer

# Create FastAPI app
app = FastAPI(
    title="DBManager API",
    description="Database introspection and documentation API",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# ============================================================================
# Request/Response Models (Pydantic)
# ============================================================================


class DatabaseCredentials(BaseModel):
    """MySQL/MariaDB connection credentials."""

    host: str
    port: int = 3306
    user: str
    password: str
    database: str

    class Config:
        example = {
            "host": "localhost",
            "port": 3306,
            "user": "root",
            "password": "secret",
            "database": "mydb",
        }


class AnalysisResponse(BaseModel):
    """Analysis result with database structure."""

    success: bool
    message: str
    database_name: str
    motor: str
    motor_version: Optional[str]
    table_count: int
    schema_count: int
    analysis_duration_ms: float
    data: Optional[Dict[str, Any]] = None

    class Config:
        example = {
            "success": True,
            "message": "Analysis completed successfully",
            "database_name": "mydb",
            "motor": "MySQL",
            "motor_version": "5.7.31",
            "table_count": 10,
            "schema_count": 1,
            "analysis_duration_ms": 150.5,
            "data": {"name": "mydb", "motor": "MySQL", "schemas": []},
        }


class ErrorResponse(BaseModel):
    """Error response."""

    success: bool
    message: str
    error: str
    details: Optional[Dict[str, Any]] = None


# ============================================================================
# API Routes
# ============================================================================


@app.get("/", tags=["Info"])
async def root():
    """API root endpoint."""
    return {
        "name": "DBManager API",
        "version": "0.1.0",
        "status": "active",
        "endpoints": {
            "analyze": "POST /analyze",
            "docs": "/docs",
            "health": "/health",
        },
    }


@app.get("/health", tags=["Info"])
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "version": "0.1.0"}


@app.post("/analyze", response_model=AnalysisResponse, tags=["Analysis"])
async def analyze(credentials: DatabaseCredentials):
    """
    Analyze database structure.

    **Request:**
    - `host`: Database host
    - `port`: Database port (default: 3306)
    - `user`: Database user
    - `password`: Database password
    - `database`: Database name

    **Response:**
    - Complete database structure as JSON
    - Schema, tables, columns, indexes, constraints
    - Foreign key relationships
    - Analysis metadata

    **Example:**
    ```bash
    curl -X POST "http://localhost:8000/analyze" \\
      -H "Content-Type: application/json" \\
      -d '{
        "host": "localhost",
        "port": 3306,
        "user": "root",
        "password": "secret",
        "database": "mydb"
      }'
    ```

    **Response:**
    ```json
    {
      "success": true,
      "message": "Analysis completed successfully",
      "database_name": "mydb",
      "motor": "MySQL",
      "table_count": 10,
      "data": {
        "name": "mydb",
        "motor": "MySQL",
        "schemas": [...]
      }
    }
    ```
    """
    import time
    import json
    from dataclasses import asdict

    try:
        start_time = time.time()

        # 1. Create inspector
        inspector = MySQLInspector(
            host=credentials.host,
            port=credentials.port,
            user=credentials.user,
            password=credentials.password,
            database=credentials.database,
        )

        # 2. Connect
        inspector.connect()

        # 3. Analyze
        analyzer = DatabaseAnalyzer(inspector)
        database = analyzer.analyze()

        # 4. Disconnect
        inspector.disconnect()

        # 5. Serialize to JSON
        duration_ms = (time.time() - start_time) * 1000

        return AnalysisResponse(
            success=True,
            message="Analysis completed successfully",
            database_name=database.name,
            motor=database.motor,
            motor_version=database.version,
            table_count=len(database.all_tables()),
            schema_count=len(database.schemas),
            analysis_duration_ms=duration_ms,
            data=database_to_dict(database),
        )

    except Exception as e:
        return AnalysisResponse(
            success=False,
            message="Analysis failed",
            database_name=credentials.database,
            motor="Unknown",
            table_count=0,
            schema_count=0,
            analysis_duration_ms=0,
            data={"error": str(e)},
        )


# ============================================================================
# Helper Functions
# ============================================================================


def database_to_dict(db) -> Dict[str, Any]:
    """Convert Database object to JSON-serializable dict."""
    from dataclasses import asdict

    return json.loads(json.dumps(asdict(db), default=str))


# ============================================================================
# Exception Handlers (Future)
# ============================================================================

# @app.exception_handler(Exception)
# async def general_exception_handler(request, exc):
#     return {"success": False, "error": str(exc)}

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
