import csv

def salvar_no_arquivo(arquivo, lista_dados):
    CAMPOS = ["mes", "rendimento", "saldo"] 
    with open(arquivo + ".csv", "w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=CAMPOS)
        escritor.writeheader()
        escritor.writerows(lista_dados)