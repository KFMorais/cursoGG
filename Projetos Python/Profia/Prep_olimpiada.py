'''
Questão 1:
n = int(input('informe o peso da melancia: ').strip())
cont = 0
for i in range(2, n, 2):
    for j in range(2, n, 2):
        if i + j == n:
            cont += 1    
if cont >= 1:
    print('Yes')
else:
    print('No')
#Questão 2:

ciclos = int(input('numero de ciclos: ').strip())

for i in range(4):
    palavra = str(input('digite a palavra ').strip().lower())
    if len(palavra) > 10:
        print(f'{palavra[0]}{len(palavra)-2}{palavra[len(palavra)-1]}')
    else:
        print(palavra)

T = int(input())
for i in range(T):
    temp = 0
    C = list(map(int,input().split()))
    A = C[temp]
    B = C[temp+1]
    
    S = A + B
    print(S)

X = list(map(int, input().split()))
A = X[0]
B = X[1]
P = A*B
if P % 2 == 0:
    print('Even')
elif P % 2 == 1:
    print('Odd')


n = int(input())
print(n)
while n != 1:
    if n % 2 == 0:
        n = int(n/2)
    elif n % 2 == 1:
        n = int((n*3)+1)
    print(n)
    
n = int(input())
sequencia = []
for i in range(1, n+1):
    sequencia.append(i)
n0 = list(map(int, input().split()))
n1 = sorted(n0)                    
if n1[(n//2)-1] != sequencia[(n//2)-1]:
    if n1[(n//4)-1] != sequencia[(n//4)-1]:
        i = 0
        while True:
            if sequencia[i] != n1[i]:
                print(sequencia[i])
                break
            i += 1
    else:
        i = 0
        while True:
            if sequencia[i] != n1[i]:
                print(sequencia[i])
                break
            i += 1
else:
    #if n1[(n//1.33)-1] != sequencia[(n//1.33)-1]:
    i = 0
    while True:
        if sequencia[i] != n1[i]:
            print(sequencia[i])
            break
        i += 1
    #else:
    #    i = 0
     #   while True:
      #      if sequencia[i] != n1[i]:
       #         print(sequencia[i])
        #        break
         #   i += 1


t = int(input())
for z in range(t):
    m = list(map(int,input().split()))
    a = m[0]
    b = m[1]
    c = m[2]
    x = m[3]
    y = m[4]
    if a + b + c >= x + y:
        if a < x:
            while a < x and c > 0:
                c -= 1
                a += 1
        if b < y:
            while b < y and c > 0:
                c -= 1
                b += 1
        if a >= x and b >= y:
            print('YES')
        else:
            print('NO')
    else:
        print('NO')
       

n = int(input().strip())
s = str(input().strip().lower())

for i in range():

if "a" in s and "b" in s:
    print('yes')
else:
    print('no')


t = int(input())

for i in range(t):
    s = int(input())
    n = list(map(int, input().split()))
        for i in range(n/2):
            if n[i] and [i+1] == 00:
                print('A')                     
            

t = int(input().strip())

for i in range(t):
    temp = list(map(int,input().split()))
    a = temp[0]
    b = temp[1]
    c = temp[2]
    if a<b<c:
        print('STAIR')
    elif a<b>c:
        print('PEAK')
    else:
        print('NONE')


v = list(map(int, input().split()))
a = v[0]
b = v[1]
c = v[2]

ao = 7 - a
bo = 7 - b
co = 7 - c

print(ao+bo+co)


n = int(input().strip())

r = n%5 #resto da divisão
d = n//5 #divisor
if r <= 2:
    pa = d * 5 
    print(pa)
else: 
    pp = (d + 1) * 5
    print(pp)

'''

e = list(map(int, input().split()))
a = e[0]
b = e[1]

m = a * 6 
if m >= b:
    print('Yes')
else:
    print('No')

