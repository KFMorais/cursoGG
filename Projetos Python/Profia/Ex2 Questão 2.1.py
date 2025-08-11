#Desafio foi interessante para melhorar base

#Entradas

dias = 1
dias_semana = ['segunda', 'terca', 'quarta', 'quinta', 'sexta', 'sabado', 'domingo']
soma = 0

while(dias <= 7):
    valor = float(input(f"Informe o valor guardado na {dias_semana[dias-1]}: "))
    dias += 1
    soma = soma + valor

print(f"O valor da soma é R$ {soma:.2f}")

#Saídas
'''
Saldo = 0
Dias = 0

while(Saldo <= Meta):
    Valor_guardado = float(input("Informe o valor guardado: "))
    Saldo = Saldo + Valor_guardado
    Dias += 1

if(Saldo >= Meta):
    print(f"Seu saldo é R$ {Saldo:.2f}")
    print(f"Você precisou de {Dias} dias para chegar na meta")
'''