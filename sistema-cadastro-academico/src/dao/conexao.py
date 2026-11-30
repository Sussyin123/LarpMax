import sqlite3
from pathlib import Path

# Caminhos absolutos baseados na estrutura de pastas
BASE_DIR = Path(__file__).resolve().parent.parent.parent
DB_PATH = BASE_DIR / "database" / "academico.db"
SCHEMA_PATH = BASE_DIR / "database" / "schema.sql"

def conectar():
    try:
        # Garante que a pasta database existe antes de conectar
        DB_PATH.parent.mkdir(parents=True, exist_ok=True)
        
        conn = sqlite3.connect(DB_PATH)
        
        # Executa o schema.sql se ele existir para garantir as tabelas
        if SCHEMA_PATH.exists():
            with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
                conn.executescript(f.read())
                
        return conn
    except sqlite3.Error as e:
        print(f"❌ Erro ao conectar ao banco SQLite: {e}")
        return None
