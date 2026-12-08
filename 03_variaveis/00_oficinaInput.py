#POR PADRÃO TODO INPUT É UMA STRING
# nome = input("Digite seu nome: ")
# print(f"Seja bem vindo {nome}!")

# CONVERTENDO INPUT  
# int(input("..."))
# float(input("..."))
linhas="="*20
cabecalho = linhas + "CABEÇALHO" + linhas + "\n"
valor1 = float(input("Digite o valor do produto: "))
quantidade = int(input("Digite a quantidade: "))
total = valor1 * quantidade
print(cabecalho)
print(f"Total={total:.2f}")
