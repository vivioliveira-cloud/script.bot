import sqlite3

def buscar_por_cpf(cpf):
    conn = sqlite3.connect("dados.db")
    cursor = conn.cursor()

    cursor.execute("SELECT nome, rg, endereco, telefone FROM pessoas WHERE cpf = ?", (cpf,))
    resultado = cursor.fetchone()

    conn.close()
    return resultado