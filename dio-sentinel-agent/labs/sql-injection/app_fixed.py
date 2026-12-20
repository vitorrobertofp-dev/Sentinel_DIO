"""
LABORATÓRIO EDUCACIONAL — VERSÃO CORRIGIDA (MITIGADA)

Correções aplicadas:
1. Consulta parametrizada (prepared statement com placeholders `?`) para mitigar SQL Injection (CWE-89).
2. Armazenamento de senhas com hash seguro (scrypt + salt aleatório) em vez de texto puro (CWE-256).
3. Comparação em tempo constante (`hmac.compare_digest`) para evitar ataques de timing.
"""

from __future__ import annotations

import hashlib
import hmac
import os
import sqlite3


def hash_password(password: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    if salt is None:
        salt = os.urandom(16)
    derived = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=2**14, r=8, p=1)
    return salt, derived


def verify_password(password: str, salt: bytes, expected_hash: bytes) -> bool:
    _, candidate = hash_password(password, salt=salt)
    return hmac.compare_digest(candidate, expected_hash)


def init_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_salt BLOB NOT NULL,
            password_hash BLOB NOT NULL,
            role TEXT NOT NULL
        )
        """
    )

    demo_users = [
        ("admin", "S3nh4Sup3rF0rt3!", "admin"),
        ("estudante", "dio123", "user"),
    ]
    for username, plain_password, role in demo_users:
        salt, pwd_hash = hash_password(plain_password)
        cursor.execute(
            "INSERT INTO users (username, password_salt, password_hash, role) VALUES (?, ?, ?, ?)",
            (username, salt, pwd_hash, role),
        )

    conn.commit()
    return conn


def login(conn: sqlite3.Connection, username: str, password: str):
    if not username or not password:
        return None

    cursor = conn.cursor()
    # SEGURO: consulta parametrizada separa código SQL de dados do usuário
    cursor.execute(
        "SELECT id, username, password_salt, password_hash, role FROM users WHERE username = ?",
        (username,),
    )
    row = cursor.fetchone()
    if row is None:
        return None

    user_id, db_username, salt, pwd_hash, role = row
    if verify_password(password, salt, pwd_hash):
        return (user_id, db_username, role)
    return None


if __name__ == "__main__":
    db = init_db()
    print("=== Laboratório Local de Login (Versão Corrigida) ===")
    user_input = input("Usuário: ")
    pass_input = input("Senha: ")

    result = login(db, user_input, pass_input)
    if result:
        print(f"[ACESSO PERMITIDO] Bem-vindo(a), {result[1]} (perfil: {result[2]})")
    else:
        print("[ACESSO NEGADO] Usuário ou senha inválidos.")
