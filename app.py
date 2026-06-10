from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello_world():
    return "Hello World!"


@app.route('/nome')
def meu_nome():

    return "Byanca Linda e Maravilhosa"

if __name__ == '__main__':
    app.run(debug=True)