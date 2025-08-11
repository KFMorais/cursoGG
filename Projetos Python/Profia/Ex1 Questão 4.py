# Atribuições

DIARIA = 30
PRECO_KM = 0.01

# Entradas

quant_dias = int(input("Quantos dias a pessoa ficou com o carro: "))
km = int(input("Quantos quilometros ela rodou: "))

# Saídas

custo_total = (quant_dias*DIARIA + km*PRECO_KM)
desconto = (custo_total*0.1)
custototalfinal = (custo_total-desconto)
print(f"O valor a ser pago é R$ {custototalfinal:.2f}")
