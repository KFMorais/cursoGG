matricula =  int(input())
h_trabalhadas = int(input())
v_hora = float(input())

salario = (h_trabalhadas * v_hora) #como faz para limitar o valor com 2 casas decimais

print(f'NUMBER = {matricula}')
print(f'SALARY = U$ {salario:.2f}')