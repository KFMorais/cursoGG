from random import randint

n_loteria = randint(0, 7525625)

print(n_loteria)

'''

print('hello, world!')

#nome = 'João' str
#idade = 23 int
#altura = 1.80 float
#e_rico = False bool

nome = input('qual seu nome? ')
idade = input('qual sua idade? ')
print(nome, 'tem', idade, 'anos')

#print(f'{nome} tem {idade} anos')

##################################################################

num1 = int(input('Digite o valor do primeiro número: '))  
num2 = int(input('Digite o valor do segundo número: ')) 

soma = num1 + num2
substração = num1 - num2
multiplicacao = num1 * num2
divisao = num1 / num2
restoDivisao = num1 % num2
exponenciacao = num1 ** num2

print(f'o resultado da soma vai ser: {soma}')
print(f'o resultado da subtração vai ser: {substração}')
print(f'o resultado da multiplicação vai ser: {multiplicacao}')
print(f'o resultado da divisão vai ser: {divisao}')
print(f'o resultado do resto da divisão vai ser: {restoDivisao}')
print(f'o resultado do exponenciação vai ser: {exponenciacao}')

#.upper
#.lower
#.capitalize
#.title

nota1 = float(input('digite a nota: '))
nota2 = float(input('digite a nota: '))
nota3 = float(input('digite a nota: '))
nota4 = float(input('digite a nota: '))

media = (nota1+nota2+nota3+nota3)/4

print(f'a média é: {media}')
'''

peso = float(input('informe seu peso: '))
altura = float(input('informes sua altura: '))

IMC = peso/altura**2

print(f'{IMC:.2f}')
