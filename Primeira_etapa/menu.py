from datetime import datetime

def mostrar_data_hora():
    agora = datetime.now()
    #Formatar a data e hora conforme solicitado
    print(f'\nAcesso em: {agora.strftime('%d/%m/%Y %H:%M:%S')}')
    print('-' * 30)

def exibir_menu(dados):
    print('Serviços de Streaming Disponíveis:')
    #Criamos uma lista com os nomes para facilitar o acesso via número
    plataformas = list(dados.keys())

    for i, nome in enumarate(plataformas, 1):
        print(f'{i} - {nome}')
        print(f'{len(plataforma) + 1} - SAIR')

    return plataformas

def processar_escolha(opcao, plataformas, dados):
    #Ajudamos o índice (opção 1 é o índice 0 da lista)
    nome_plataforma = plataforma[opcao - 1]
    preco_mensal = dados[nome_plataforma]

    #Regra de negócio: valor_anual = preço_mensal * 12
    preco_anual = preco_mensal * 12

    print(f"\n--- Detalhes: {nome_plataforma} ---")
    print(f"Mensalidade: R$ {preco_mensal:.2f}")
    print(f"Custo Anual: R$ {preco_anual:.2f}")
    print("-" * 30)