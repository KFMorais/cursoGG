N = float(input())

notas = [100, 50, 20, 10, 5, 2, 1, 0.50, 0.25, 0.10, 0.05, 0.01]
resultado = []
resultado.append(int(N//100))
temp = N%100

for i in range ((len(notas))-1):
    resultado.append(int(temp // notas[i+1]))
    temp = temp%notas[i+1]
    
print('NOTAS:')
for i in range(6):
    print(f'{resultado[i]} nota(s) de R$ {notas[i]:.2f}')    
print('MOEDAS:')
for i in range(6):
    print(f'{resultado[i+6]} moeda(s) de R$ {notas[i+6]:.2f}')