entrada = list(map(float,input().split()))
A = entrada[0]
B = entrada[1]
C = entrada[2]

pi = 3.14159

TRIANGULO = (A*C)/2
CIRCULO = pi*C**2
TRAPEZIO = ((A+B)*C)/2
QUADRADO = B**2
RETANGULO = A * B

print (f'TRIANGULO: {TRIANGULO:.3f}')
print (f'CIRCULO: {CIRCULO:.3f}')
print (f'TRAPEZIO: {TRAPEZIO:.3f}')
print (f'QUADRADO: {QUADRADO:.3f}')
print (f'RETANGULO: {RETANGULO:.3f}')
