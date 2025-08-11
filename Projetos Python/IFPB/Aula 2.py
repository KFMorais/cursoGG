# Questão 2

n = int(input())
while n <= 0:
  print ('Valor inválido')
  n = int(input())

resultado = n
for i in range(n-1, 1,-1):
  resultado = resultado * i
print(resultado)

#Questão 4
#versão revisada

cont = 0
soma = 0
while cont <5:
  try:
    idade = int(input())
    if idade < 0:
      print('voce inseriu um valor menor que zero!')
      continue
    cont += 1
    soma += idade
  except:
    print('valor inválido')

#Versão com uma falha
for i in range(5):
  try:
    idade = int(input())
    while idade <=0:
      print('valor inválido')  
      idade = int(input())  
  except ValueError:
    print('valor inválido')
    idade = int(input())
  soma = soma + idade
print(soma)

