vendas = [100, 250, 150, 300]
i = 0
while i < len(vendas):
    valor = float(input(f"{i+1}.Valor da venda: "))
    while valor<=0:
        valor = float(input(f"Digite um valor válido: "))
    vendas.append(valor)
    print(f"Venda {i+1}: R$ {vendas[i]:.2f}")
    i += 1
    print(f"Total: R$ {sum(vendas):.2f}")
    print("-"*40)