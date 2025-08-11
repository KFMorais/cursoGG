questoes_port = 50
questões_mat = 35
per_aprov_port = 50*80/100
per_aprov_matem = 21
per_aprov_red = 7
aprovado = 0

n_portugues = 0

while (n_portugues >= 0):
    n_portugues = int(input('Informe a quantidade de questões certas de Portugues: '))
    if(n_portugues < 0):
          break  
    n_matematica = int(input('Informe a quantidade de questões certas de Matemática: '))
    n_redacao = float(input('Informe sua nota da Redacão: '))
    if(n_portugues >= per_aprov_port) and (n_matematica >= per_aprov_matem) and (n_redacao >= per_aprov_red):
        aprovado = aprovado + 1
    
print(aprovado)