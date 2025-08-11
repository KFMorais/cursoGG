n_vendedor = input()
salario = float(input())
vt_vendas = float(input())

adicional = vt_vendas * 0.15

remuneração = (salario + adicional)

print(f'TOTAL = R$ {remuneração:.2f}')