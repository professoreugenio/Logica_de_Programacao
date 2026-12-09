# DESAFIO 9 - Consumo de combustível

print("=" * 40)
print("     CONSUMO DE COMBUSTÍVEL")
print("=" * 40)

# Solicite a distância percorrida.
distancia = float(input("Distância percorrida (km): "))

# Solicite os litros consumidos.
litros = float(input("Litros consumidos: "))

# Calcule o consumo médio.
consumo = distancia / litros

# Exiba o resultado.
print("-" * 40)
print(f"Distância percorrida: {distancia:.2f} km")
print(f"Combustível consumido: {litros:.2f} L")
print(f"Consumo médio: {consumo:.2f} km/L")
print("=" * 40)