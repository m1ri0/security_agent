import contextlib
import hashlib
import hmac
import secrets
import sqlite3


def hash_password(password: str) -> str:
    """Gera um hash seguro com salt aleatório usando scrypt (formato: salt:hash)."""
    salt = secrets.token_bytes(16)
    derived_key = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return f"{salt.hex()}:{derived_key.hex()}"


def verify_password(password: str, stored_value: str) -> bool:
    """Verifica a senha usando comparação em tempo constante."""
    try:
        salt_hex, key_hex = stored_value.split(":", 1)
        salt = bytes.fromhex(salt_hex)
        expected_key = bytes.fromhex(key_hex)
    except ValueError:
        return False

    derived_key = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return hmac.compare_digest(derived_key, expected_key)


def login(username: str, password: str) -> str:
    with contextlib.closing(sqlite3.connect("database.db")) as conn:
        cursor = conn.cursor()

        # Consulta parametrizada: '?' garante que username seja tratado apenas como dado
        cursor.execute(
            "SELECT password_hash FROM users WHERE username = ?",
            (username,),
        )
        result = cursor.fetchone()

    if result and verify_password(password, result[0]):
        return "Access granted."
    return "Access denied."