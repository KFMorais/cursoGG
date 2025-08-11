tipo, tamanho = map(int, input().split())

m = []

for i in range(tipo):
    l = list(map(int,input().split()))
    m.append(l)

for i in range (int(input())): #numero de vendas
    temp = list(map(int,input().split())) #mapeamento da venda
    indice = list(temp[0] - 1, temp[1] - 1) #conversão para indice para viabilizar ação


print(indice) 


#Estudar lista para retomar essa questão!!!

