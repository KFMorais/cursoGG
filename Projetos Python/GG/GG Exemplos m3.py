'''
#for i, e in enumerate(minha_lista): ///um lembrete!!!
#sorted(lista) /// para ordenar uma lista
#tupla.index(itemaserlocalizado)  /// 
 
exemplo = ('bode', 'zebu', 'cavalo', 'poico')
tupla = (1, 3, 5, 7, 3) 
print(tupla[0]) 
print(tupla[1:3])
print(exemplo[0])

print(sorted(exemplo))
print(exemplo.index('cavalo'))
print(tupla.index(3)) ##### Atenção #####
print(tupla.index(3,2)) ##### Atenção 2 #####

#Variáveis compostas: tuplas, listas e discionários (conceito)

lanche = () - Tuplas
lanche = [] - Listas
lanche = {} - Dicionários

OBS: Lembrar que em fatiamento o ultimo elemento não é considerado 
Exemplo:
lanche = ('hamburguer', 'suco', 'pizza', 'pudim')
print(lanche[1:3])
Vai imprimir não vai imprimir pudim

'''
#TUPLAS (Imutáveis)

#Linha de raciocínio 1

#lanche = ('hamburguer', 'suco', 'pizza', 'pudim')

#print(lanche[-2:])
#lanche[1] = 'refrigerante' ====> Errado porque tuplas são imutáveis!!!

#for comida in lanche:
#    print(comida)

#for i in range(len(lanche)):
#    print(lanche[i])

#for e, i in enumerate(lanche):
#    print(i, e)

#print(sorted(lanche))

#Linha de raciocínio 2

#a = (2, 5, 4)
#b = (5, 8, 1, 2)
#c = (b+a)
#print(c)
#print(len(c))
#print(c.count(5))
#print(c.index(4))
#print(c.index(5,1))                    # Novidade <=== Deslocamento

#Linha de raciocínio 3

#pessoa = ('Klewerton', 39, 'M', 100.88)
#print(pessoa)
#del(pessoa)                  # Novidade <=== uso de delete (del) - só pode deletar a tupla complete // não parcial
#print(pessoa)

'''
#LISTAS []
lanche = ['feijao', 'arroz']
#Inserção de item
lanche.insert(0,'batata')   #inserindo um item numa posição específica
                            #o append insere item no final, diferente o insert que eu posso escolher a
                            #posição da minha inserção
print(lanche)

#Exclusão de item
#por índice
lanche.pop(3) 
lanche.pop() 
dellanche[3]
#por conteúdo
lanche.remove('feijao') -- 1º ocorrência

#INTERESSANTÍSSIMO:
#Para fazer uma lista de números crescentes eu estava fazerndo um for e dando o comando append dentro dele...
#Posso fazer isso diretamente na variável
numeros = list(range(1,100))  #INTERESSANTÍSSIMO // #INTERESSANTÍSSIMO // #INTERESSANTÍSSIMO
print(numeros)

num = [2, 6, 4, 9]
num.sort()                #é assim que usa... antes do print da variável
print(num)
print(num.sort(reverse=True))


valores = [] #// valores - list()

valores.append(5)
valores.append(9)
valores.append(4)

for i, valor in enumerate(valores):
    print(f'O índice é {i} e o valor é {valor}...')
print('Cheguei ao final da lista')
'''

#INTERESSANTÍSSIMO // #INTERESSANTÍSSIMO // #INTERESSANTÍSSIMO
'''
a = [1, 2, 3 , 5, 6 ]
#b = a      # aqui faz uma vinculação com 'a'. SE ALTERAR 'b' altera 'a' TAMBÉM (ASSIM b[2] = 4)
b = a[:]    # aqui faz uma cópia de 'a'
b[2] = 4   
print(a)
print(b)


'''
# insert, pop, remove, sort, sort/reverse, del E COPIAR UMA LISTA

'''
teste = list()
teste.append('Klewerton')
teste.append('39')
print(teste)

galera = list()
galera.append(teste[:])
teste[0] = 'Maria'
teste[1] = 22
galera.append(teste[:])
print(galera)
'''

#galera = [['Maria', 19], ['Claudio', 60], ['Henzo', 4], ['Nicoly', 52]]
#print(galera[0][0])

#for w in galera:
#    print(w)

#for X in galera:
#    print(X[0])


#for h in galera:
#    print(f'{h[0]} tem {h[1]} anos de idade')

'''

galera = list()
dado = list()

for i in range(3):
    dado.append(input('Nome: '))
    dado.append(int(input('Idade: ')))
    galera.append(dado[:])
    dado.clear()

for j in galera:
    if j[1] >= 21:
        print(f'{j[0]} tem {j[1]} anos')
    else:
        print(f'{j[0]} tem menos de 21 anos de idade')
    
'''

#DICIONÁRIOS
# dados = {}
# dados = dict()
#chaves, valor e itens
#keys, values e items

#dados['DN'] = 'M'
#deldados['DN']


'''
pessoas = {
          'Nome': 'Klewerton',
          'Sexo': 'M',
          'Idade': 39
          }

'''
#pessoas['Peso'] = 48.5             ############## Lógica diferente!!! ##############
#pessoas['Nome'] = 'Roberto'
#del pessoas['Sexo']

#print(pessoas['Idade'])
#print(f'{pessoas['Nome']}')
#print(pessoas.keys())
#print(pessoas.values())
#print(pessoas.items())

#for i in pessoas.keys():
#    print(i)

#for j in pessoas.values():
#   print(j)

#for k, m in pessoas.items():
#   print(k, m)
'''
Brasil = []

estado1 = {'uf':'Rio de Janeiro','sigla':'RJ',}
estado2 = {'uf':'São Paulo','sigla':'SP',}

Brasil.append(estado1)
Brasil.append(estado2)


print(Brasil)
'''


estado = dict()
brasil = list()
for i in range(3):
    estado['uf'] = input('Unidade Federativa ')
    estado['sigla'] = input('Sigla do Estado ') 
    brasil.append(estado.copy()) #INTERESSANTÍSSIMO // #INTERESSANTÍSSIMO // #INTERESSANTÍSSIMO
print(brasil)


