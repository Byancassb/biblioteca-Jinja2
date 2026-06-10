import json

def carregar_dados():
    try:
        with open('categoria.json', 'r', encoding='utf-8') as arquivo:
            #Transformar o texto do JSON em um dicionário Python
            dados = json.load(arquivo)
        return dados
    except FileNotFoundError:
        print('Erro: O arquivo categorias.json não foi encontrado.')
        return{}