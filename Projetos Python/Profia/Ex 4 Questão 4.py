T = int(input('Tipo de chá informado pela coordenação: '))
r_competidor = list(map(int,input('informe: ').split()))
contador = 0

#for i in range (5):
for i in range (len(r_competidor)):
    if (r_competidor[i] == T):
        contador = contador + 1

print(contador)