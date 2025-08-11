#Atribuições

#Entradas
Entrada = int(input("O valor do pH é: "))
while (Entrada != -1):
    if(Entrada>7):
        print("BASICA")
    elif(Entrada<7):
        print("ACIDA")
    else:
        print("NEUTRA")
    Entrada = int(input("O valor do pH é: "))

