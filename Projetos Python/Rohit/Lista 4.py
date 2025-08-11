t = int(input().strip()) #número de casos de teste
x = 1 #soma esse valor quando não tem números repetidos
for i in range(t):
    n,c = list(map(int, input().split())) #n = quantidade de números informados c = soma esse valor para numeros iguais
    a = list(map(str, input().split()))
    for i in range(n):
        
