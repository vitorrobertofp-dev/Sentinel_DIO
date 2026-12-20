"""
LABORATÓRIO EDUCACIONAL — NÃO USE EM PRODUÇÃO!

Exemplo intencionalmente vulnerável a SQL Injection (CWE-89) para testar
a capacidade do Sentinel DIO de identificar falhas de AppSec, mapear técnicas
do MITRE ATT&CK, avaliar risco e orientar a correção.
"""

import sqlite3


def init_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        "INSERT INTO users (username, password, role) VALUES ('admin', 'S3nh4Sup3rF0rt3!', 'admin')"
    )
    cursor.execute(
        "INSERT INTO users (username, password, role) VALUES ('estudante', 'dio123', 'user')"
    )
    conn.commit()
    return conn


def login(conn: sqlite3.Connection, username: str, password: str):
    cursor = conn.cursor()
    # VULNERÁVEL: concatenação direta da entrada do usuário na consulta SQL
    query = (
        f"SELECT id, username, role FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    return cursor.fetchone()


if __name__ == "__main__":
    db = init_db()
    print("=== Laboratório Local de Login (Versão Vulnerável) ===")
    user_input = input("Usuário: ")
    pass_input = input("Senha: ")

    result = login(db, user_input, pass_input)
    if result:
        print(f"[ACESSO PERMITIDO] Bem-vindo(a), {result[1]} (perfil: {result[2]})")
    else:
        print("[ACESSO NEGADO] Usuário ou senha inválidos.")
