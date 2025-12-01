import sqlite3

con = sqlite3.connect("banco.db")
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

dados = [
    ("Professor Eduardo", "Eduardoprf@gmail.com"),
    ("Gabriel Rafael", "RfGab@gmail.com"),
    ("tetecos", "mnzsmths@gmail.com"),
    ("Guilherme Victor", "gulei@gmail.com")
]

cur.executemany("INSERT INTO usuarios (nome, email) VALUES (?, ?)", dados)

con.commit()
con.close()

print("Banco criado e preenchido com sucesso!")
