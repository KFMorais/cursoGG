#Atribuições

maximo = 18
livro = 0
soma = 0
ciclo = 0
quant_livros = 0

#Entradas

while(soma < maximo):
    livro = int(input("informe o peso do livro: "))
    soma = soma + livro
    ciclo = ciclo + 1
    if (soma > maximo):
        ciclo = ciclo - 1
    

print(ciclo)