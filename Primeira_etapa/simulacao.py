def calculo_de_meses():

    capital_inicial = float(input("Digite o seu investimento inicial: R$"))
    aporte_mensal = float(input("Digite seu aporte mensal: R$"))
    taxa_juros = float(input("Digite a taxa de juros (sem %): "))
    numero_meses = int(input("Digite o número de meses: "))
    montante = capital_inicial * ((taxa_juros / 100)  + 1)
    contador = 1
    print(f"O valor retornado no mês 1 foi de: {montante}")
    for meses in range(2, numero_meses + 1):
        montante = (montante + aporte_mensal) * (1 + (taxa_juros / 100))
        print(f"O valor retornado no mês {meses}: {montante:.2f}")
        contador +=1

def meta_financeira():

    capital_inicial = float(input("Digite o seu investimento inicial: R$"))
    aporte_mensal = float(input("Digite seu aporte mensal: R$"))
    taxa_juros = float(input("Digite a taxa de juros (sem %): "))
    meta = float(input("Digite a meta a ser alcançada: "))
    saldo = capital_inicial
    mes = 1
    while saldo < meta:
        if mes == 1:
            saldo = capital_inicial * ((taxa_juros / 100)  + 1)
        else:
            capital_inicial = saldo + aporte_mensal
            saldo = capital_inicial * ((taxa_juros / 100)  + 1)
        rendimento = saldo - capital_inicial
        print(f"Mês: {mes} - Rendimento: R${rendimento:.2f} - Saldo: R${saldo:.2f}")
        dicio = {
            "mes": mes,
            "rendimento": round(rendimento,2),
            "saldo": round(saldo,2)
        }
        simulacao.append(dicio)
        mes += 1
    return simulacao