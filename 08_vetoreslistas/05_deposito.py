depositos = []
saldo = 0
for i in range(3):
    deposito = float(input(f"{i+1}º Valor Depósito "))
    while  deposito <=0:
        deposito =float(input(f"Depósite valores acima de 0"))
    depositos.append(deposito)
    saldo = sum(depositos)

print(f"Saldo atual: {saldo}")

