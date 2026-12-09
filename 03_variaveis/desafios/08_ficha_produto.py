# DESAFIO 8 - Ficha de produto

print("=" * 40)
print("        CADASTRO DE PRODUTO")
print("=" * 40)

# Solicite nome, preço e quantidade do produto.
nome = input("Nome do produto: ")
preco = float(input("Preço unitário: R$ "))
quantidade = int(input("Quantidade: "))

# Calcule o valor total do produto.
total = preco * quantidade

# Exiba as informações usando f-strings.
print("=" * 40)
print("          FICHA DO PRODUTO")
print("=" * 40)

print(f"Produto: {nome}")
print(f"Preço unitário: R$ {preco:.2f}")
print(f"Quantidade: {quantidade} unidades")
print(f"Valor total: R$ {total:.2f}")

print("=" * 40)