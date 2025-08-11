#for i in range (3, 10, 3):
#    print('oi',i)

#stop, start e step
#se coloca apenas 1, funciona como stop; se coloca 2, o 1º funciona com star e step é de quando em quando

#para cada i dentro da sequecia iniciada, encerrada e de pula de tanto em tanto 

i = int(input('informe um número: '))
divisor = 0

for x in range (1, i+1, 1):
    resultado = i % x
    if (resultado == 0):
        divisor = divisor + 1

if (divisor > 2):
    print ('Não')
else:
    print ('Sim')