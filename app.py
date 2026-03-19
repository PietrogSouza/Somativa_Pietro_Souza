from flask import Flask, render_template, redirect
import mysql.connector
from model.alunos import mostrar_alunos
from model.comentarios import mostrar_comentarios

app = Flask(__name__)

@app.route("/")
@app.route("/home")
def pagina_principal():
    return render_template("index.html")


@app.route("/alunos")
def pagina_aluno():
    alunos = mostrar_alunos()
    return render_template("aluno.html", alunos = alunos)



@app.route("/comentarios")
def pagina_comentarios():
    comentarios = mostrar_comentarios()
    return render_template("comentario.html", comentarios = comentarios)








if __name__ == "__main__":
    app.run(debug=True)