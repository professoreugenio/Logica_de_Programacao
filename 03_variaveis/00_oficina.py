nome = "Eugênio Márcio" #string
idade = 55 # inteiro (int)
naturalidade = "Quixeramobim"
estado = "Ceará"
salario = format(1250.90,".2f") #float
status = True #booleano
linha = "#"*40
print(linha)
print(f"Nome: {nome} : {type(nome)}")
print(f"Idade: {idade} : {type(idade)}")
print(f"Salário: R$ {salario} : {type(salario)}")
print(f"Status: {status}: {type(status)}")
print(linha)