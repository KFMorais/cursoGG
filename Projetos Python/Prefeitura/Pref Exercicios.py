
#Questão 1

nome = input('digite seu nome: ')

print(f'Olá, {nome}! Seja bem-vindo!')

#Questão 2
n1 = int(input('digite um número: '))     #para o tipo de problema seria o adequado colocar float?
n2 = int(input('digite um número: '))

soma = n1 + n2

print(f'A soma é {soma}.')

#Questão 3
n1 = int(input('digite um número: '))    #para o tipo de problema seria o adequado colocar float?
n2 = int(input('digite um número: '))

multiplicacao = n1 * n2

print(f'O resultado da multiplicação é {multiplicacao}.')

#Questão 4
a_atual = int(input('digite o ano atual: '))
dn = int(input('digite seu ano de nascimento: '))

idade = a_atual - dn

print(f'Você tem {idade} anos.')

#Questão 5
largura = float(input('digite a largura: '))
altura = float(input('digite a altura: '))

area = largura * altura

print(f' A área do retângulo é {area:.2f}.')

#Questão 6
Celsius = float(input('informe a temperatura em graus Celsius: '))

Fahrenheit = Celsius * 1.8 + 32

print(f'A temperatura em Fahrenheit é {int(Fahrenheit)}.')

#Questão 7
n = int(input('informe um número: '))

d = 2*n
m = int(n/2)
print(f'O dobro é {d} e a metade é {m}.')

#Questão 8
valor = float(input('Informe o valor da conta: '))
q_pessoas = int(input('O valor será dividida para quantas pessoas? '))

cota = valor/q_pessoas

print(f'Cada pessoa deve pagar R$ {cota:.2f}.')

#Questão 9
v_compra = float(input('Valor total da compra: '))
t_pago = float(input('Valor pago pelo cliente: '))

troco = t_pago - v_compra

print(f'O troco é R$ {troco:.2f}.')

#Questão 10a
n = int(input('informe um número: '))

qua = n**2
cub = n**3

print(f'O quadrado é {qua} e o cubo é {cub}.')

#Questão 10b
from math import pow
n = int(input('informe um número: '))
print(f'O quadrado é {int(pow(n, 2))} e o cubo é {int(pow(n, 3))}.')
