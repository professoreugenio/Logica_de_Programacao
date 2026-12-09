# DESAFIO 6 - Área de um terreno

print("=" * 40)
print("       ÁREA DE UM TERRENO")
print("=" * 40)

# Solicite largura e comprimento.
largura = float(input("Informe a largura (m): "))
comprimento = float(input("Informe o comprimento (m): "))

# Calcule a área.
area = largura * comprimento

# Exiba o resultado.
print("=" * 40)
print("        DADOS DO TERRENO")
print("=" * 40)

print(f"Largura: {largura:.2f} m")
print(f"Comprimento: {comprimento:.2f} m")
print(f"Área total: {area:.2f} m²")

print("=" * 40)