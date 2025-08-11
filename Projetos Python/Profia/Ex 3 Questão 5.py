#Atribuições

m_dia = 100
d_semana = 1
dias_cumpr_meta = 0
m_entregas = 0

#Entradas

while(d_semana < 8):
    r_dia = int(input('Informe o resultado do dia: '))
    if(r_dia >= m_dia):
        dias_cumpr_meta = dias_cumpr_meta + 1      
    m_entregas = m_entregas + r_dia
    d_semana = d_semana + 1

media = int(m_entregas / 7)

#Saídas

print(dias_cumpr_meta)
print(media)