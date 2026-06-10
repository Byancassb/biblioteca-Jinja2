#Esse código simula o crescimento de investimentos ao longo do tempo, utilizando o conceito de juros compostos. Ele possui duas funções principais com objetivos diferentes:

#calculo_de_meses: Calcula o saldo final após um período de tempo determinado pelo usuário.

#meta_financeira: Calcula quanto tempo (quantos meses) leva para atingir um valor específico de dinheiro.

#Aqui está o código com os comentários detalhados em cada linha:

# Define a função para calcular o montante após um número fixo de meses
def calculo_de_meses():
    # Solicita os dados de entrada e converte para os tipos numéricos adequados (float e int)
    capital_inicial = float(input("Digite o seu investimento inicial: R$"))
    aporte_mensal = float(input("Digite seu aporte mensal: R$"))
    taxa_juros = float(input("Digite a taxa de juros (sem %): "))
    numero_meses = int(input("Digite o número de meses: "))
    
    # Calcula o rendimento apenas do primeiro mês sobre o capital inicial
    montante = capital_inicial * ((taxa_juros / 100)  + 1)
    contador = 1
    
    # Exibe o resultado do primeiro mês
    print(f"O valor retornado no mês 1 foi de: {montante}")
    
    # Loop que percorre do mês 2 até o limite definido pelo usuário
    for meses in range(2, numero_meses + 1):
        # Soma o aporte mensal ao montante acumulado e aplica os juros sobre o total
        montante = (montante + aporte_mensal) * (1 + (taxa_juros / 100))
        # Exibe o saldo atualizado com duas casas decimais
        print(f"O valor retornado no mês {meses}: {montante:.2f}")
        contador += 1

# Define a função para descobrir em quanto tempo se atinge uma meta de dinheiro
def meta_financeira():
    # Coleta de dados financeiros iniciais
    capital_inicial = float(input("Digite o seu investimento inicial: R$"))
    aporte_mensal = float(input("Digite seu aporte mensal: R$"))
    taxa_juros = float(input("Digite a taxa de juros (sem %): "))
    meta = float(input("Digite a meta a ser alcançada: "))
    
    saldo = capital_inicial
    mes = 1
    # simulacao = [] # Nota: A lista 'simulacao' deve ser inicializada aqui para evitar erros
    
    # Executa o cálculo enquanto o saldo acumulado for menor que a meta desejada
    while saldo < meta:
        if mes == 1:
            # No primeiro mês, aplica juros apenas sobre o capital inicial
            saldo = capital_inicial * ((taxa_juros / 100)  + 1)
        else:
            # Nos meses seguintes, soma o saldo anterior + aporte e aplica os juros
            capital_inicial = saldo + aporte_mensal
            saldo = capital_inicial * ((taxa_juros / 100)  + 1)
        
        # Calcula quanto o dinheiro rendeu especificamente naquele mês
        rendimento = saldo - capital_inicial
        print(f"Mês: {mes} - Rendimento: R${rendimento:.2f} - Saldo: R${saldo:.2f}")
        
        # Cria um dicionário para armazenar os dados do mês atual
        dicio = {
            "mes": mes,
            "rendimento": round(rendimento, 2),
            "saldo": round(saldo, 2)
        }
        # Adiciona o dicionário à lista de simulação para histórico (requer lista simulacao inicializada)
        simulacao.append(dicio)
        mes += 1
        
    return simulacao # Retorna a lista com todo o histórico da simulação


#Pontos de atenção no código:
#Variável Global: A lista simulacao não está declarada dentro da função meta_financeira. Para o código funcionar sem erros, você deve adicionar simulacao = [] logo no início da função.

#Lógica de Juros: O código aplica os juros após somar o aporte mensal. Isso significa que o dinheiro que você acabou de depositar já rende juros no mesmo mês.

#Retorno: No final do seu código original, havia um simulacao4. Corrigi para simulacao para seguir a lógica da variável criada.


#Para executar o seu script diretamente pelo terminal, o processo é bem simples. Imagine que o terminal é o "controlador" e o Python é o "motor" que vai ler o seu arquivo.

#Aqui está o passo a passo exato:

#1. Salve o arquivo corretamente
#Certifique-se de que o seu código está salvo em um arquivo com a extensão .py. Vamos supor que o nome seja simulador.py.

#2. O comando principal
#No terminal (CMD, PowerShell ou Terminal do Mac/Linux), você usará o comando:

#Bash
#python simulador.py
#Nota: Em alguns sistemas (especialmente Mac e Linux), o comando pode ser python3 simulador.py.