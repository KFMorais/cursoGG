'''
#Questão A

S = input()

a = int(S[0])
b = int(S[2])

produto = a * b

print(produto)

#Questão B

n = int(input().strip())
z = list(map(int,input().split()))

soma = 0
soma2 = 0
for i in range(1,n+1):
    soma += i
    if i != n:
       soma2 += z[i-1] 

res = soma - soma2
print(res)

#Questão C

N = input()
a = int(N[0])
b = int(N[1])
c = int(N[2])
s = (f'{b}{c}{a}')
s2 = (f'{c}{a}{b}')

print(s, s2)

#Questão D

N = int(input().strip())
v = 'Takahashi'
soma = 0
for i in range(N):
    S = str(input().strip())
    if S == v:
        soma += 1

print(soma)

#Questão E

N = int(input().strip())
S = list(map(int,input().split()))

validador = 0
for i in range(1, N):
    if S[i-1] < S[i]:
        validador += 1

if validador == N-1:
    print('Yes')
else:
    print('No')

#Questão F

N = int(input().strip())
print(f'{int(N)}', end=" ") 
while N != 1:
    if N % 2 == 0: #par
        N = N/2
    else: #impar
        N = N*3+1
    print(f'{int(N)}', end=" ")
'''


