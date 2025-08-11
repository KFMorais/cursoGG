'''
l1 = [1,1,5]
l2 = [2,5,2]
l3 = [5,9,3]
matriz = [l1, l2, l3]

#for i in matriz:
#    print(i)
#                    3
soma = 0
for i in range(len(matriz)):
    for j in range (len(matriz[0])): #3
                    soma = soma + matriz[i][j]

print(soma)

soma2 = 0

for i in range(len(matriz)):
    for j in range (len(matriz[0])): #3
                    if i == j:
                        soma2 = soma2 + matriz[i][j]    

print(soma2)

'''

from random import choice
c1 = []
c2 = []
c3 = []
c4 = []
c5 = []

M = [c1, c2, c3, c4, c5]

numeros = []
for i in range(1, 76):
    numeros.append(i)

tentativas = 0
while True:
    valor = choice(numeros)
    numeros.remove(valor)
    tentativas += 1
    if valor <=15 and len(c1) < 5:
        c1.append(valor)
    elif 15 < valor <=30 and len(c2) < 5:
        c2.append(valor)
    elif 30 < valor <=45 and len(c3) < 4:
        c3.append(valor)
    elif 45 < valor <=60 and len(c4) < 5:
        c4.append(valor)
    elif 60 < valor <=75 and len(c5) < 5:
        c5.append(valor)
    if len(c1) == 5 and len(c2) == 5 and len(c3) == 4 and len(c4) == 5 and len(c5) == 5:
        break

print (sorted(c1))
print (sorted(c2))
print (sorted(c3))
print (sorted(c4))
print (sorted(c5))
print (tentativas)
'''
for i in range(10):
    print(c1[i],' '.join())
    print(c2[i+1],' '.join())
    print(c3[i+2],' '.join())
    print(c4[i+3],' '.join())
    print(c5[i+4],' '.join())

    #Junção: ''.join(variável)
'''