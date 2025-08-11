#Letra C:

a = float(input())
b = float(input())
c = float(input())

if a == 0:
  print('Não é equação do segundo grau')

else:
  delta = (b**2)-4*a*c
  if delta < 0:
    print('Não existe raiz.')
  elif delta == 0:
    print('Raiz única')
  else:
    x1 = ((-b) + (delta**0.5))/2*a
    x2 = ((-b) - (delta**0.5))/2*a
    print(x1)
    print(x2)
