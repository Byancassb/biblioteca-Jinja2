import csv  # Importa a biblioteca nativa do Python para manipulação de arquivos CSV

def salvar_no_arquivo(arquivo, lista_dados):
    # Define o cabeçalho (nomes das colunas) que o arquivo CSV terá
    CAMPOS = ["mes", "rendimento", "saldo"] 
    
    # Abre (ou cria) um arquivo com o nome fornecido + a extensão .csv
    # 'w' -> modo de escrita (write)
    # encoding='utf-8' -> garante que símbolos como R$ e acentos funcionem corretamente
    # newline="" -> evita que o Python pule linhas extras entre os dados
    with open(arquivo + ".csv", "w", encoding="utf-8", newline="") as f:
        
        # Cria um "escritor" especializado em transformar dicionários em linhas de CSV
        escritor = csv.DictWriter(f, fieldnames=CAMPOS)
        
        # Escreve a primeira linha do arquivo com os nomes das colunas (mes, rendimento, saldo)
        escritor.writeheader()
        
        # Pega a lista de dicionários (os dados da simulação) e escreve tudo de uma vez no arquivo
        escritor.writerows(lista_dados)







        #Para executar o seu script diretamente pelo terminal, o processo é bem simples. Imagine que o terminal é o "controlador" e o Python é o "motor" que vai ler o seu arquivo.

#Aqui está o passo a passo exato:

#1. Salve o arquivo corretamente
#Certifique-se de que o seu código está salvo em um arquivo com a extensão .py. Vamos supor que o nome seja simulador.py.

#2. O comando principal
#No terminal (CMD, PowerShell ou Terminal do Mac/Linux), você usará o comando:

#Bash
#python simulador.py
#Nota: Em alguns sistemas (especialmente Mac e Linux), o comando pode ser python3 simulador.py.