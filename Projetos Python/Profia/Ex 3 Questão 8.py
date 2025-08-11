
#n entre 0 e 12
#n = -1 encerra o programa

n = 0

while (True):
    n = int(input('informe um número: '))
    if (n == -1):
        break
    
    fatorial = 1
    contador = n
    
    while (True):
        fatorial = fatorial * contador #repensar para poder fixar e "conseguir" utilizar em outros programas
        contador = (contador-1)
        print(fatorial)
        if(contador  == 1):
            break
                            