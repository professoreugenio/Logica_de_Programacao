linhas = "="*40
cabecalho = linhas + "\nCONTROLE DE ESTOQUE\n"+linhas
produto= "\nComputador i8 18Gb Ram, SSD 500Gb"
valor = 1850.90
quantidade = 3
q = quantidade

exibir = cabecalho + produto 
valortotal = valor * quantidade
v = valortotal
print(exibir)
print(f"Valor: R$ {valor:.2f}")
print(f"Quantidade: {q} Unidades")
print(f"Valor total:R$ {v:.2f}")
print(linhas)
print(linhas)