import base64
import hashlib
import hmac
import sqlite3


def verificar_senha(senha: str, senha_armazenada: str) -> bool:
    """Compara a senha com um hash no formato scrypt$N$r$p$salt$hash."""
    try:
        algoritmo, n, r, p, salt_b64, hash_b64 = senha_armazenada.split("$")
        if algoritmo != "scrypt":
            return False

        salt = base64.b64decode(salt_b64, validate=True)
        hash_esperado = base64.b64decode(hash_b64, validate=True)
        hash_informado = hashlib.scrypt(
            senha.encode("utf-8"),
            salt=salt,
            n=int(n),
            r=int(r),
            p=int(p),
            dklen=len(hash_esperado),
        )
        return hmac.compare_digest(hash_informado, hash_esperado)
    except (ValueError, TypeError, UnicodeError):
        return False


def fazer_login(usuario: str, senha: str) -> str:
    """Autentica um usuário sem concatenar dados de entrada na consulta SQL.

    A tabela deve guardar o hash na coluna ``password_hash``, e não a senha
    em texto puro. Exemplo de formato: scrypt$16384$8$1$<salt-base64>$<hash-base64>.
    """
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    try:
        with sqlite3.connect("banco_de_dados.db") as conexao:
            cursor = conexao.execute(
                "SELECT password_hash FROM usuarios WHERE username = ?",
                (usuario,),
            )
            resultado = cursor.fetchone()
    except sqlite3.Error:
        # Não expõe detalhes internos do banco a quem tenta autenticar.
        return "Acesso Negado."

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."
