# DESAFIO 3 - Total de compras

print("=" * 40)
print("        SISTEMA DE COMPRAS")
print("=" * 40)

# Solicite o nome de dois produtos.
produto1 = input("Nome do primeiro produto: ")
produto2 = input("Nome do segundo produto: ")

# Solicite o preço de cada um.
preco1 = float(input("Preço do primeiro produto: R$ "))
preco2 = float(input("Preço do segundo produto: R$ "))

# Some os valores.
total = preco1 + preco2

# Exiba o total.
print("=" * 40)
print("         RESUMO DA COMPRA")
print("=" * 40)

print(f"Produto 1: {produto1}")
print(f"Preço: R$ {preco1:.2f}")

print("-" * 40)

print(f"Produto 2: {produto2}")
print(f"Preço: R$ {preco2:.2f}")

print("-" * 40)
print(f"Total da compra: R$ {total:.2f}")
print("=" * 40)