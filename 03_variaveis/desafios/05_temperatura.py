# DESAFIO 5 - Conversão de temperatura

print("=" * 40)
print("      CONVERSOR DE TEMPERATURA")
print("=" * 40)

# Solicite a temperatura em Celsius.
celsius = float(input("Informe a temperatura em Celsius: "))

# Calcule Fahrenheit.
fahrenheit = (celsius * 1.8) + 32

# Exiba o resultado.
print("=" * 40)
print("       RESULTADO DA CONVERSÃO")
print("=" * 40)

print(f"Temperatura em Celsius: {celsius:.2f} °C")
print(f"Temperatura em Fahrenheit: {fahrenheit:.2f} °F")

print("=" * 40)