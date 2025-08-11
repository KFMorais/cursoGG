#Atribuições

professores = 7
ciclo = 0
q_capsulas = 0
soma = 0
xicaras = 0
xpp = 0

#Entradas

while(ciclo < professores):
    cx = int(input("quantidade de caixas: ")) 
    tm = str(input("tamanho das caixas (P ou G): "))
    if (tm.title() == "P"):
        q_capsulas = cx * 10
    if (tm.title() == "G"):
        q_capsulas = cx * 16
    soma = q_capsulas + soma #total de cápsulas
    ciclo += 1

xicaras = soma * 2 #total de xícaras
xpp = int(xicaras / 7) #isso me traz apenas o numero inteiro, não aproveitando as casas decimais

#Saidas

print(f"Quantidade total de cápulas de café doadas: {soma}")
print(f"Quantidade de xícaras que cada Professor poderá beber {xpp}") 
