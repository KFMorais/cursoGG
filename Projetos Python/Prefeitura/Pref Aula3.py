opcao = 0

while opcao != 3:
    print('''
Bem vindo a ouvidoria
Digite:
1) Para listar os elogios
2) Para adicionar os elogios
3) Para sair do programa
''')
    opcao = int(input('Escolha uma opção: ').strip())

criar com calma!!!























numeros = []

while len(numeros) < 6:
    numeros.append(int(input('Informe o numero: ').strip()))

print(numeros)



nomes = ['Jose', 'Maria', 'Pietra']
print(nomes)
nomes[1] = 'Paula'
print(nomes)


#variável.pop(indice) = deleta pelo índice
nomes.pop(0)
print(nomes)

#tuple != listas - característica de imutabilidade = situação a ser utilizada
fds = ('sábado', 'domingo')
print(type(fds))


from time import sleep

opcao = 0
saldo = 1120

print('Seja Bem Vindo!')
sleep(2)

while (opcao != 4):
    print(f'''Escolha sua opção:
1) Visualizar Saldo
2) Sacar
3) Depositar
4) Sair
''')
    opcao = int(input(': ').strip())
    if (opcao == 1):
        print(f'Seu saldo é R$ {saldo:.2f}')
    elif (opcao == 2):
        v_sacado = int(input('Informe o valor a ser sacado: ').strip())
        saldo = saldo - v_sacado
        print(f'Seu novo saldo é R$ {saldo:.2f}')
    elif (opcao == 3):
        v_depositado = int(input('Informe o valor a ser depositado: ').strip())
        saldo = saldo + v_depositado
        print(f'Seu novo saldo é R$ {saldo:.2f}')
    elif (opcao > 4) or (opcao < 1):
        print('Opcão inválida')

print('Volte Sempre!!!')

