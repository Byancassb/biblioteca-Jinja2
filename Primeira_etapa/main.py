from menu import carregar_dados, exibir_menu, calcular_banho

def main():
    dados = carregar_dados()
    
    if not dados:
        return

    while True:
        lista_racas = exibir_menu(dados)
        try:
            escolha = int(input("\nEscolha o número da raça (ou 0 para sair): "))
            
            if escolha == 0:
                print("Sistema encerrado. Até logo!")
                break
            
            if 1 <= escolha <= len(lista_racas):
                raca_escolhida = lista_racas[escolha - 1]
                preco_base = dados[raca_escolhida]
                
                peso = float(input(f"Qual o peso do {raca_escolhida} (kg)? "))
                
                calcular_banho(raca_escolhida, preco_base, peso)
                
                input("\nPressione Enter para continuar...")
            else:
                print("Opção inválida! Tente novamente.")
                
        except ValueError:
            print("Entrada inválida! Por favor, digite apenas números.")

if __name__ == "__main__":
    main()