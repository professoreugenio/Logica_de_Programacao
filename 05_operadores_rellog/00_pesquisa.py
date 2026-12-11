frase = "Era uma vez uma rã ranzinza e o sapo perneta"
pesquisa = input("Digite uma pesquisa: ")
res1 = frase.find(pesquisa) # retorna posição
res2 = pesquisa in frase # in retorna true ou falsegt
print(f"Frase {frase}")
print(f"Encontrou ({pesquisa}) na frase?: {res1} ")
print(f"Encontrou ({pesquisa}) na frase?: {res2}")
