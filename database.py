import sqlite3
from datetime import date
from pathlib import Path

DB_PATH = Path(__file__).parent / "financas.db"

CATEGORIAS_PADRAO = [
    ("Salário", "Receitas"),
    ("Freelance", "Receitas"),
    ("Rendimentos", "Receitas"),
    ("Alimentação", "Despesa"),
    ("Moradia", "Despesa")
]