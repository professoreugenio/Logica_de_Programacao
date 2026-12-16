produtos = [
    "Computador",
    "Monitor",
    "Teclado",
    "Mouse"
]

preco = [
    2500.9,
    450,
    75,
    45
]

estoque = [
    20,
    10,
    5,
    20
]

t = len(produtos)
linhas = "-"*60 + "\n"
while True:
    pos = int(input("Digite um número: "))
    pos = pos -1
    if pos < t and pos >-t:
        print(f"CONSULTA")
        print(linhas)
        print(f"PRODUTO: {produtos[pos]}")
        print(f"VALOR: R$ {preco[pos]:.2f}".replace(".",","))
        print(f"ESTOQUE: {estoque[pos]}")
        total = estoque[pos]*preco[pos]
        print(f"VALOR ESTOQUE: R$ {total:.2f}".replace(".",","))
        print(linhas)
    else:
        print(f"Numero inválido: {pos}")
