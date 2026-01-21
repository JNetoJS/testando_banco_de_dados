import sqlite3
import hashlib

conexao = sqlite3.connect('banco.db')
cursor = conexao.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT UNIQUE,
    senha_hash TEXT
)
""")

print("CADASTRO DE USUÁRIO")

nome = input("Digite seu nome: ")
email = input("Digite seu email: ")
senha = input("Digite sua senha: ")

senha_hash = hashlib.sha256(senha.encode()).hexdigest()

try:
    cursor.execute("""INSERT INTO usuarios (nome, email, senha_hash)
    VALUES (?, ?, ?)""", (nome, email, senha_hash))
    print(f"Usuário '{nome}' cadastrado com sucesso!")

except sqlite3.IntegrityError:
    print("Erro: Este email já está cadastrado!")

except Exception as e:
    print(f"Ocorreu um erro: {e}")


cursor.execute("""
CREATE TABLE IF NOT EXISTS progresso(
    usuario_id INTEGER,
    livro_id INTEGER,
    pagina INTEGER DEFAULT 0,
    PRIMARY KEY (usuario_id, livro_id),
    FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
)
""")

conexao.commit()
conexao.close()
