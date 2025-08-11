'''
#Questão 1
t = int(input().strip())

for i in range(t):
    e = int(input().strip())
    print(e*2)
'''
'''
#Questão 2

n = int(input().strip())
s = str(input().strip().upper())
if s.count("A") > s.count("D"):
    print("Anton")
elif s.count("A") < s.count("D"):
    print("Danik")
elif s.count("A") == s.count("D"):
    print("Friendship")
'''
'''
#Questão 3 Errado

s = str(input().strip().upper())
t = str(input().strip().upper())
n = len(s)
ss = ''
for i in range(n):
    n = n-1
    ss += s[n]

if ss == t:      
    print('YES')
else:
    print('NO')
'''
'''
#Questão 4

n = list(map(int, input().split()))
h = list(map(int, input().split()))
alimite = n[1]
largura = 0
for i in range(n[0]):
    if h[i] > alimite:
        largura += 2
    else:
        largura += 1

print(largura)
'''
'''
#Questão 5

s = input().strip()
maiusculas = 0
minusculas = 0
for i in range(len(s)):
    if s[i].isupper() == True:
        maiusculas += 1

    if s[i].islower() == True:
        minusculas += 1
if maiusculas > minusculas:
    print(s.upper())
elif maiusculas <= minusculas:
    print(s.lower())
'''
    