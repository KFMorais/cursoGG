nota,soma = [],0
v = (int(input()))
if 0 < v <= 5:
    for i in range(v):
        nota.append(float(input()))
    for i in range(v):
        print(f"Nota {i+1}:",f"{nota[i]:.1f}")
        soma += nota[i]
    print(f"Média: {soma/v:.2f}")
else:
    print("Numero de notas inválido.")