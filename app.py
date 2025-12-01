from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Função para conectar ao banco
def conectar():
    return sqlite3.connect("banco.db")

# ------------------------------
# ROTA PRINCIPAL
# ------------------------------
@app.route("/")
def index():
    con = conectar()
    cur = con.cursor()
    cur.execute("SELECT id, nome, email FROM usuarios")
    usuarios = cur.fetchall()
    con.close()
    return render_template("index.html", usuarios=usuarios)

# ------------------------------
# ROTA PARA SALVAR NOVO USUÁRIO
# ------------------------------
@app.route("/add", methods=["POST"])
def add():
    nome = request.form["nome"]
    email = request.form["email"]

    con = conectar()
    cur = con.cursor()
    cur.execute("INSERT INTO usuarios (nome, email) VALUES (?, ?)", (nome, email))
    con.commit()
    con.close()

    return redirect("/")

# ------------------------------
# INICIAR O SERVIDOR
# ------------------------------
if __name__ == "__main__":
    app.run(debug=True)
