import json 
 
pessoas = [] 
 
for i in range(2): 
    nome = input("Nome: ") 
    idade = int(input("Idade: ")) 
 
    pessoa = { 
        "nome": nome, 
        "idade": idade 
    } 
 
    pessoas.append(pessoa) 
 
# salvar no arquivo JSON 
with open("pessoas.json", "w", encoding="utf-8") as arquivo: 
    json.dump(pessoas, arquivo, indent=4, ensure_ascii=False)