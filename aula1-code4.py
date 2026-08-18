#NOME: Leonam Fonseca da Conceição Silva
#DATA: 18/08/2026
#PROFESSOR: RODRIGO MEDEIROS VILELA
#CURSO: Programação em jogos digitais

#--- LIVE CODE: Aula 03 - Tipos de Dados e Strings ---

#1. Trabalhando com números (int e float)
#Explicar aos alunos a necessidade de converter o input de texto para número
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura (ex 1.75): "))

#Manipulação de Textos (STRINGS)
frase = input("Dgite uma frase que você gosta: ")

print("\n--- ANALIZANDO SEUS DADOS ---")
#Fazendo cálculos simples com os números
print("Sua idade daqui à 5 anos será: ", idade + 5)
print("Sua altura em centímentros é: ", altura * 10, "cm")

#3. Usando Métodos de String
#Explicar o que o .upper(), .lower() e o len() fazem
print("Sua frase toda em MAIÚSCULAS: ", frase.upper())
print("Sua frase toda em minúsculas: ", frase.lower())
print("Sua frase digitada tem", len(frase), "caracteres(incluindo espaços)")
print("----------------------")
