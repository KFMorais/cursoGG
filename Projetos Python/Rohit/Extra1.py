'''
n = int(input())
a = list(map(int, input().split()))
sequencia = 0
for i in range(n-1):
    if a[i] == a[i+1]:
        sequencia += 1
    else:
        sequencia = 0
    if sequencia == 2:
        break
if sequencia == 2:
    print('Yes')
else:
    print('No')

'''
'''
N = int(input().strip())
X = list(map(int,input().split()))
Z = 0

while True:
    B = X.count(X[Z])
    if B >= 3: 
        print('Yes')
        break
    Z += 1
    if Z == N-1:
        print('No')
        break

'''
'''
N = int(input().strip())
X = list(map(int,input().split()))
Z = 0

while True:
    if X[Z] == X[Z+1] == X[Z+2]:
        print('Yes')
        break
    if Z == N-2:
        print('No')
        break
    Z += 1

'''
'''
A = int(input().strip())
if 400%A == 0:
    print(f'{int(400/A)}')
else:
    print(-1)
'''
'''
N = int(input().strip())
S = str(input().strip())
T = str(input().strip())
Z = 0
for i in range(N):
    if S[i] != T[i]:
        Z += 1
print(Z)
'''
'''
c
Z = '=='
Y = '-'

if N%2 == 1: #impar 
    print(f'{Z[0]:-^{N}}')
if N%2 == 0: #par 
    print(f'{Z:-^{N}}')
'''
'''
N = int(input().strip())
S = list(map(int,input().split()))
i = 0
while True:
    if (S[i])+1 != S[i+1]:
        print('No')
        break

    if i+1 == N-1:
        print('Yes')
        break
    i += 1
'''
'''
N = int(input().strip())
S = list(map(int,input().split()))
i = 0
while True:
    if (S[i]) >= S[i+1]:
        print('No')
        break

    if i+1 == N-1:
        print('Yes')
        break
    i += 1
'''
'''
S = str(input().strip())
Z = S.count('2')
print(f'{2:2^{Z}}')
'''
'''
S = str(input().strip())
Z = S.count('2')
print(f'{2:2^{Z}}')
'''
'''
Entrada = str(input().strip())
S1 = Entrada[0: 4]
S2 = Entrada[5: 9]

if S1 == 'sick' and S2 == 'sick':
    print(1)
elif S1 == 'fine' and S2 == 'fine':
    print(4)
elif S1 == 'sick' and S2 == 'fine':
    print(2)
elif S1 == 'fine' and S2 == 'sick':
    print(3)
'''
'''
s1,s2 = map(str, input().lower().split())
if s1 == 'fine' and s2 == 'fine': #os dois bem
    print(4)
elif s1 == 'sick' and s2 == 'sick': #os dois doentes
    print(1)
elif s1 == 'sick' and s2 == 'fine': #taka. doente e aoki bem
    print(2)
else: #taka. bem e aoki doente
    print(3)
'''
'''
#Questão abc388_a

S = str(input().strip())

print(f'{S[0]}UPC')
'''
'''
#Questão abc387_a

A, B = list(map(int, input().split()))
print((A+B)**2)
'''
'''
#Questão abc386_a = dificil = pedir ajuda a Danilo

base = list(map(int, input().split()))
soma = 0
z = 4
w = 1
total = []
for i in range(3):
    for j in range(w,z): #w=3 // z=4
        if base[i] == base[j]: 
            soma += 1
    total.append(soma)    
    w += 1
print(total)
'''
'''
#Questão abc385_a

A, B, C = list(map(int, input().split()))

while True:
    if A == B == C:
        print('Yes')
        break
    elif A == B+C:
        print('Yes')
        break
    elif B == A+C:
        print('Yes')
        break
    elif C == A+B:
        print('Yes')
        break
    else:
        print('No')
        break   
'''
'''
#Questão abc384_a chatinha
 
Entrada = list(map(str, input().split()))
N = int(Entrada[0])
C1 = Entrada[1]
C2 = Entrada[2]

S = str(input().strip())

Z = ''

for i in S:
    if i != C1:
        Z += C2
    if i == C1:
        Z += C1
    
print(Z)
'''
'''
#Questão abc383_a #dificil - não consegui!!!

N = int(input().strip())
T, V = list(map(int,input().split())) 
L = V 
for i in range(N-1):
    Ta, Va = T, L 
    T, V = list(map(int,input().split())) 
    L = (Va - (T - Ta)) 
    if L < 0: 
        L = 0    
    L = L + V 
print(L)

'''
'''

N = int(input().strip())
Tl = []
litros = 0
Ta = 0
T = 0
V = 0
for i in range(N):
    Va = V
    Ta = T
    T, V = list(map(int,input().split()))
    Tl.append(T)
    litros += V
    if i != 0:
        if Va < (T - Ta):
           litros += (T - Ta) - Va

Temp = Tl[N-1] - Tl[0]
print(Temp)
print(litros)

print(litros - Temp)





#Questão abc383_a #dificil - não consegui!!!

'''


t = int(input().strip())
j = 1
soma = 0
for i in range(t):
    n = int(input().strip()) #5
    z = str(input()) #.@@@@
    while True:
        if j == (n-2):
            limite = n
            break
        elif z[j] == '*' and z[j+1] == '*':
            limite = j
            break
        j += 1
    for i in range(limite):
        if z[i] == '@':
            soma += 1
    print(soma)
    soma = 0
    j = 1
     
















'''

t = int(input().strip())

soma = 0
j = 1
espinhos = 0
for i in range(t):
    n = int(input().strip())
    z = str(input())
    while True:
        if z[j] == '@':
            soma += 1 
        if (j-2) < n-3:
            if z[j+1] == '*' and z[j+2] == '*':
                break
        elif (j+1) == n:
            break
        j += 1
    print(soma)
    j = 1
    soma = 0
'''