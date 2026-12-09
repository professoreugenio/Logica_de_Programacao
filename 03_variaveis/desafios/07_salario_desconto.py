# DESAFIO 7 - Salário com desconto

print("=" * 40)
print("       CÁLCULO DE SALÁRIO")
print("=" * 40)

# Solicite o salário.
salario = float(input("Informe o salário: R$ "))

# Solicite o valor do desconto.
desconto = float(input("Informe o desconto: R$ "))

# Calcule o salário final.
salario_final = salario - desconto

# Exiba o resultado.
print("=" * 40)
print("         RESUMO SALARIAL")
print("=" * 40)

print(f"Salário bruto: R$ {salario:.2f}")
print(f"Desconto: R$ {desconto:.2f}")
print(f"Salário final: R$ {salario_final:.2f}")

print("=" * 40)