from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def inicio():
    nome = "Turma de programação"
    curso = "Python com HTML"

    return render_template
'index.html'