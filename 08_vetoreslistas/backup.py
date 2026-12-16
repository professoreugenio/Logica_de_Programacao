produtos = ["Mouse", "Teclado", "Monitor"]
linha = "-"*60
i = 0

while i < len(produtos):
    new=input("Novo: ")
    produtos.append(new)
    n =0
    print(linha)
    for i in range(len(produtos)):
        n=i+1
        print(f"{n} {produtos[i]} - ({i})")
    print(linha)


