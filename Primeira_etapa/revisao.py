import csv  # Importa o módulo para criar e manipular arquivos de planilha (.csv)

def valida_float(mensagem):
    """
    Esta função serve para garantir que o usuário digite apenas números.
    Ela trata erros de digitação para o programa não fechar sozinho.
    """
    while True:  # Cria um loop infinito até que uma entrada válida seja fornecida
        try:
            # Tenta converter o texto digitado pelo usuário em um número decimal (float)
            valor = float(input(mensagem))
            if valor < 0:  # Verifica se o número é negativo
                print("Por favor, digite um valor positivo.")
                continue  # Volta para o início do loop
            return valor  # Sai da função devolvendo o valor correto
        except ValueError:
            # Caso o usuário digite letras ou símbolos, o Python executa este bloco
            print("Entrada inválida! Digite apenas números (ex: 1000.50).")

def calcular_evolucao(valor_inicial, aporte_mensal, taxa_juros, meses=None, meta=None):
    """
    Função principal de cálculo. O 'meses=None' e 'meta=None' permitem que
    a mesma função seja usada para os dois tipos de simulação do projeto.
    """
    historico = []  # Lista que vai guardar os dicionários com os dados de cada mês
    saldo = valor_inicial  # Define o ponto de partida do dinheiro
    taxa_decimal = taxa_juros / 100  # Converte a porcentagem (ex: 1%) em decimal (0.01)
    mes = 0  # Contador de meses

    while True:  # Loop de simulação
        # Verifica se o critério de parada por TEMPO foi atingido
        if meses is not None and mes >= meses:
            break
        
        # Verifica se o critério de parada por META foi atingido
        if meta is not None and saldo >= meta:
            break
        
        mes += 1  # Incrementa o mês atual
        rendimento = saldo * taxa_decimal  # Calcula quanto o dinheiro rendeu naquele mês
        saldo += rendimento + aporte_mensal  # Atualiza o saldo: (Saldo Anterior + Juros + Novo Aporte)
        
        # O .append adiciona um 'registro' daquele mês na nossa lista de histórico
        historico.append({
            'Mês': mes,
            'Rendimento': round(rendimento, 2),  # round(x, 2) arredonda para 2 casas decimais
            'Saldo': round(saldo, 2)
        })
    
    return historico  # Retorna a lista completa com todos os meses calculados

def salvar_csv(historico):
    """
    Função de Persistência de Dados. Transforma a lista de meses em um arquivo real.
    """
    if not historico:  # Se a lista estiver vazia (usuário não simulou nada)
        print("Nenhuma simulação encontrada para salvar.")
        return

    nome_arquivo = input("Digite o nome do arquivo para salvar (sem .csv): ")
    if not nome_arquivo.endswith('.csv'):  # Garante que o arquivo termine com .csv
        nome_arquivo += '.csv'

    try:
        # 'with open' abre o arquivo. 'mode=w' é para escrita. 'newline=' evita linhas em branco extras.
        with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as arquivo:
            colunas = ['Mês', 'Rendimento', 'Saldo']  # Define os títulos das colunas
            # DictWriter é uma ferramenta que mapeia as chaves do dicionário para o CSV
            escritor = csv.DictWriter(arquivo, fieldnames=colunas)
            
            escritor.writeheader()  # Escreve a primeira linha (cabeçalho)
            escritor.writerows(historico)  # Escreve todas as linhas da simulação de uma vez
        print(f"Sucesso! Arquivo '{nome_arquivo}' gerado.")
    except Exception as e:
        print(f"Erro ao salvar arquivo: {e}")

def menu():
    """
    Função de Interface. Controla o que aparece na tela e as escolhas do usuário.
    """
    simulacao_atual = []  # Variável para manter os dados da última simulação na memória
    
    while True:  # Mantém o menu ativo até o usuário escolher sair
        print("\n=== SIMULADOR DE INVESTIMENTOS PRO ===")
        print("1. Simular por Tempo Fixo")
        print("2. Calcular Tempo para Meta")
        print("0. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            # Usa a função de validação para cada entrada de dados
            v_ini = valida_float("Valor inicial (R$): ")
            aporte = valida_float("Aporte mensal (R$): ")
            taxa = valida_float("Taxa de juros mensal (%): ")
            tempo = int(valida_float("Quantidade de meses: "))
            
            # Executa o cálculo enviando o parâmetro 'meses'
            simulacao_atual = calcular_evolucao(v_ini, aporte, taxa, meses=tempo)
            
            # Loop 'for' para exibir cada mês calculado no terminal para o usuário
            for item in simulacao_atual:
                print(f"Mês {item['Mês']}: Rendimento R${item['Rendimento']} | Saldo: R${item['Saldo']}")
                
        elif opcao == '2':
            v_ini = valida_float("Valor inicial (R$): ")
            aporte = valida_float("Aporte mensal (R$): ")
            taxa = valida_float("Taxa de juros mensal (%): ")
            meta = valida_float("Qual sua meta financeira (R$): ")
            
            # Executa o cálculo enviando o parâmetro 'meta'
            simulacao_atual = calcular_evolucao(v_ini, aporte, taxa, meta=meta)
            
            if simulacao_atual:
                # Pega o último item da lista (simulacao_atual[-1]) para mostrar o resultado final
                print(f"\n--- Resultado da Meta ---")
                print(f"Você atingirá sua meta em {simulacao_atual[-1]['Mês']} meses.")
                print(f"Saldo final projetado: R${simulacao_atual[-1]['Saldo']}")
            
        elif opcao == '0':
            # Chama a função de salvar antes de encerrar o programa
            salvar_csv(simulacao_atual)
            print("Encerrando... Tenha um ótimo futuro financeiro!")
            break  # Quebra o loop do menu e finaliza o programa
        else:
            print("Opção inválida! Tente novamente.")

# Este comando garante que o programa só comece a rodar se este arquivo for executado diretamente
if __name__ == "__main__":
    menu()