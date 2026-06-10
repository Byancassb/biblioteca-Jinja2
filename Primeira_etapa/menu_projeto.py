import simulacao
import dadoscsv

def menu():
    while True:
        print("\n=== SIMULADOR DE INVESTIMENTOS PRO ===")
        print("1. Simular por Tempo Fixo")
        print("2. Calcular Tempo para Meta")
        print("0. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            simulacao.calculo_de_meses()
            nome = input("Digite o nome do arquivo para salvar: ")
            dadoscsv.salvar_no_arquivo(nome, simulacao)
            pass 
        elif opcao == '2':
            simulacao.meta_financeira()
            nome = input("Digite o nome do arquivo para salvar: ")
            dadoscsv.salvar_no_arquivo(nome, simulacao)
            pass            
        elif opcao == '0':
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()