produto = input("Digite o nome do produto: ")
valor = float(input("Digite o valor do produto: "))
estoque_inicial = int(input("Digite o estoque inicial: "))
entrada = int(input("Digite a quantidade recebida: "))
saida = int(input("Digite a quantidade vendida: "))

estoque_final = estoque_inicial + entrada - saida

print("\nMOVIMENTAÇÃO DE ESTOQUE")
print("Produto:-----------------", produto)
print("Estoque inicial:---------", estoque_inicial,"Und ----R$", estoque_inicial*valor)
print("Entrada:-----------------", entrada,"Und -----R$",entrada*valor)
print("Saída:  -----------------", saida,"Und -----R$", saida*valor)
print("Estoque final:-----------", estoque_final,"Und -----R$", estoque_final*valor)
