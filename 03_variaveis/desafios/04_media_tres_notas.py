# DESAFIO 4 - Média de três notas

print("=" * 40)
print("       CONTROLE DE NOTAS")
print("=" * 40)

# Solicite o nome do aluno.
nome = input("Nome do aluno: ")

# Solicite três notas.
nota1 = float(input("Informe a primeira nota: "))
nota2 = float(input("Informe a segunda nota: "))
nota3 = float(input("Informe a terceira nota: "))

# Calcule a média.
media = (nota1 + nota2 + nota3) / 3

# Exiba o boletim.
print("=" * 40)
print("          BOLETIM ESCOLAR")
print("=" * 40)

print(f"Aluno: {nome}")
print(f"Primeira nota: {nota1:.2f}")
print(f"Segunda nota: {nota2:.2f}")
print(f"Terceira nota: {nota3:.2f}")

print("-" * 40)
print(f"Média final: {media:.2f}")
print("=" * 40)