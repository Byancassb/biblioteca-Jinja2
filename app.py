from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # Certifique-se de usar o return e passar os dados dos livros!
    livros = [
        {"isbn": "978-85", "titulo": "Dom Casmurro", "autor": "Machado de Assis", "ano_publicacao": "1899", "genero": "Romance"}
    ]
    return render_template('index.html', livros=livros)

if __name__ == "__main__":
    app.run(debug=True)