'''
lista != tupla

tupla: gasta menos memória e é utilizado principalmente para situações que os itens não serão alterados

Dicionários (se assemelha a ideia das listas) 

Chaves : Valores

exemplo:

sig - mun = {"PB": "Paraíba"}

dados_cliente = {
    'nome':'Klewerton Morais',
    'idade':23,
    'endereco':'Av Assis Chateaubriand'
}

dados_cliente['CPF'] = '057573'

del dados_cliente['idade']
print (dados_cliente['nome'])
print (dados_cliente)
print (len(dados_cliente))

numeros = [0,1,2,3,4,5,6]

print(min(numeros))
print(max(numeros))
print(sum(numeros))

cadastro = {}

cadastro['nome'] = input('informe o Nome: ')
cadastro['cpf'] = input('informe o CPF: ')
cadastro['sexo'] = input('informe o sexo: ')

print(cadastro)

#dic[chave] = valor

#input(cadastro[]).strip()

def cumprimentar(nome):
    return print (f'Olá {nome} tudo bem')

def cumprimentar (nome, idade):
    return print (f'Olá {nome}, você tem {idade} anos.')

cumprimentar ('João', 23)

def calcular_rendimento (qtd_horas, valor_hora):
    qtd_horas = float(qtd_horas)
    valor_hora = float(valor_hora)

    rendimento = valor_hora * qtd_horas

    return rendimento

print(calcular_rendimento(20,6))

import pyautogui

'''

