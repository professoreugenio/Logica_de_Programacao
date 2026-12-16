produtos = ["Compytador","Teclado"]
preco = [2500,85]
estoque = [10,10]

prod = input("Digite o nome do produto:")
prc = float(input("Digite o valor:"))
estq = int(input("Digite a quantidade:"))

produtos.append(prod)
preco.append(prc)
estoque.append(estq)

linha = "-"*60
q="\n"

for i in range(len(produtos)):
    n = i+1
    print(linha)
    total = preco[i]*estoque[i]
    print(f"{n}.{produtos[i]} - Preço: {preco[i]} Estoque:{estoque[i]} Total: {total}")
print(q)    
    
