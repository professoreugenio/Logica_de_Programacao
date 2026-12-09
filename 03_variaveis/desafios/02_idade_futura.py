# DESAFIO 2 - Calculadora de idade futura

print("=" * 50)
print("      CALCULADORA DE IDADE FUTURA")
print("=" * 50)

# Solicite o nome.
nome = input("Informe seu nome: ")

# Solicite a idade atual.
idade = int(input("Informe sua idade atual: "))

# Calcule a idade futura.
idade_futura = idade + 5

# Exiba o resultado.
print("=" * 50)
print("           RESULTADO")
print("=" * 50)

print(f"Nome: {nome}")
print(f"Idade atual: {idade} anos")
print(f"Idade futura: {idade_futura} anos")

print("-" * 50)

print(f"{nome}, daqui a 5 anos você terá {idade_futura} anos.")

print("=" * 50)