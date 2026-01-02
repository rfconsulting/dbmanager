"""
Setup entry point para DBManager como paquete de Python.
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="dbmanager",
    version="0.1.0",
    author="CTO",
    description="Plataforma profesional de mapeo y documentación de bases de datos",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/dbmanager",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Natural Language :: Spanish",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Database",
        "Topic :: Documentation",
        "Topic :: System :: Monitoring",
    ],
    python_requires=">=3.11",
    install_requires=[
        "mysql-connector-python>=8.2.0",
        "typer>=0.9.0",
        "rich>=13.7.0",
        "pydantic>=2.0.0",
        "sqlalchemy>=2.0.0",
        "networkx>=3.0",
        "jinja2>=3.1.0",
        "fastapi>=0.104.0",
        "uvicorn[standard]>=0.24.0",
    ],
    extras_require={
        "dev": [
            "pytest==7.4.3",
            "pytest-cov==4.1.0",
            "black==23.12.0",
            "flake8==6.1.0",
            "pylint==3.0.3",
            "mypy==1.7.1",
        ],
    },
    entry_points={
        "console_scripts": [
            "dbmanager=dbmanager.cli.main:main",
        ],
    },
)
