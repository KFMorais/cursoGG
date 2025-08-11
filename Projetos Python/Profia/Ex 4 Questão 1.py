entrada = []
resultado = 0
x = 0

for i in range (10):
    entrada.append(int(input('valores a serem armazenados: ')))

valorcomparador = int(input('valor a ser comparado: '))

while(x < 10):
    if (valorcomparador == entrada[x]):
        resultado = resultado + 1
    x = x+1

print(resultado)
