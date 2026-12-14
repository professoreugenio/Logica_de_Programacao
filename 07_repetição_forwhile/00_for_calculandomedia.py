total = 0

for i in range(1, 5):
    nota = float(input(f"Nota {i}: "))
    total += nota

media = total / 4

print(f"Média: {media:.2f}")
