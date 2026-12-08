# Solicite o nome.
# Solicite a idade atual.
# Calcule a idade futura.
# Exiba o resultado.
nome = input("Digite seu nome: ")
idade = int(input("Digite a idade atual: "))
idadefutura = idade+5
linha = "="*40
quebra="\n"
titulo = "\nCÁLCULO IDADE\n"
cabecalho = linha+titulo+linha
print(cabecalho)
print(f"Nome: {nome}")
print(f"idade atual: {idade} anos")
print(f"Idade futura daqui há 5 anos: {idadefutura} anos")
print(quebra+linha)