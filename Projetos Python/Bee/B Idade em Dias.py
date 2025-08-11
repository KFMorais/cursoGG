ano = 365
meses = 30

idade = int(input())

a = int(idade / ano) #quantidade de anos 1
b = (idade % ano) #valor para dividir por 30
c = int(b/30) #quantidade de meses
d = (b % 30)

print(f'{a} ano(s)')
print(f'{c} mes(es)')
print(f'{d} dia(s)')


