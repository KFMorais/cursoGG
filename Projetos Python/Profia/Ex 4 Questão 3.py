'''
#array
a_itens = []
n_menor = 0
z = 0

#tamanho do array
n_itens = int(input('tamanho do array: '))

#momento que são lançadas as informações do array
for i in range (n_itens):
    a_itens.append(int(input('lance um numero: ')))

for i in range (n_itens):
    if (a_itens[z]) < (a_itens[n_itens-1]):
        z = 0
        n_itens = (n_itens-1) - 1
    else:
        z = z+1

print(a_itens[0])
'''
#função list
    #l=list()

'''
l = list(map(int, input().split()))
print(l)
'''
#objeto = [2, 4, 6, 8]

'''for e in (objeto):
    print(e)

for i, e in enumerate(objeto):
    print(i, e)
'''

itens = list(map(int, input('informe os valores').split()))

menor = itens[0]
posicao = 0

for i, e in enumerate(itens):
    if e < menor:
        menor = e
        posicao = i

print(menor, posicao)


