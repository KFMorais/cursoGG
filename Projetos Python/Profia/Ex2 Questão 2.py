#Atribuições

#Entradas

Meta = float(input("Poliana informe o valor do veículo: "))

#Saídas

Saldo = 0
Dias = 0

while(Saldo <= Meta):
    Valor_guardado = float(input("Informe o valor guardado: "))
    Saldo = Saldo + Valor_guardado
    Dias += 1

if(Saldo >= Meta):
    print(f"Seu saldo é R$ {Saldo:.2f}")
    print(f"Você precisou de {Dias} dias para chegar na meta")
