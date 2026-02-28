import sqlite3

conn = sqlite3.connect("dados.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS pessoas (
    cpf TEXT PRIMARY KEY,
    nome TEXT,
    rg TEXT,
    endereco TEXT,
    telefone TEXT
)
""")

# Dados fictícios
dados = [
    ("12345678900", "João Silva", "1234567", "Rua A, 123", "81999999999"),
    ("98765432100", "Maria Souza", "7654321", "Av B, 456", "81988888888"),
]

cursor.executemany("INSERT OR REPLACE INTO pessoas VALUES (?, ?, ?, ?, ?)", dados)

conn.commit()
conn.close()

print("Banco criado com sucesso.")