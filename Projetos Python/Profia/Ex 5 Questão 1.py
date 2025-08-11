x = int(input('Informe o valor de X: ').strip())
y = int(input('Informe o valor de Y: ').strip())

if (x >= -8) and (x <= 8):
    if (y >= 0) and (y <=8):
        print("S")
    else:
        print('N')
else:
    print('N')

#ctrl + d várias vezes === Dica