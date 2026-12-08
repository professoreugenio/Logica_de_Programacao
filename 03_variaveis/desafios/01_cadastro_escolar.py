# Solicite o nome do aluno.
# Solicite a série.
# Solicite o turno.
# Exiba um resumo do cadastro.
nome = input("Digite o nome do aluno: ")
serie = input("Digite a série do aluno: ")
turno = input("Digite o truno do aluno: ")
linha = "="*40
quebra="\n"
titulo = "\nCADASTRO ESCOLAR\n"
cabecalho = linha+titulo+linha
print(cabecalho)
print(f"Nome do aluno: {nome}")
print(f"Série aluno: {serie}º ano")
print(f"Turno do aluno: {turno}")
print(quebra+linha)