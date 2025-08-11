import os
menu = 1
ouvidoria,elogios = [],[]
os.system('cls')
while menu != '0':
    if menu != 'a':
        menu = input('''Bem-vindo a ouvidoria
    1 - Cadastrar ouvidoria
    2 - Excluir ouvidoria
    3 - Visualizar ouvidorias
    0 - Sair
Escolha uma opção: ''')
    indice = 0
    if menu == "1" or menu == 'a':
        os.system('cls')
        print("Cadastro de ouvidoria")
        menu = input('''1 - Elogio
2 - Reclamação
3 - Voltar ao menu
Escolha: ''').strip()
        if menu == '1':
            elogios.append(input("Digite o seu elogio: ").title())
            if input('''Deseja modificar seu texto digitado?
    1 - Sim
    2 - Não
Escolha: ''') == '2':
                print("O ouvidoria foi cadastrado com sucesso!") 
            else:
                menu = 'a'
                elogios.remove(elogios[len(elogios)-1])
        elif menu == '2':
            ouvidoria.append(input("Digite sua crítica: ").title())
            if input('''Deseja modificar seu texto digitado?
    1 - Sim
    2 - Não
Escolha: ''') == '2':
                print("O ouvidoria foi cadastrado com sucesso!") 
            else:
                menu = 'a'
                ouvidoria.remove(ouvidoria[len(ouvidoria)-1])
        elif menu == '3':
            menu = 5
            os.system('cls')
        else:
            os.system('cls')
            print("Opção inválida!")
            menu = 5
    elif menu == "2":
        os.system('cls')
        print("Exclusão de ouvidoria")
        menu = input('''1 - Elogio
2 - Reclamação
3 - Voltar ao menu
Escolha: ''').strip()
        if menu == '1':
            for mensagem in elogios:
                indice += 1
                print(f'{indice} - {mensagem}')
            id_ouvidoria = int(input("Item da ouvidoria: "))
            if input('''Tem certeza?
    1 - Sim
    2 - Não
Escolha: ''') == '1':
                elogios.pop(id_ouvidoria-1)
                print(f"O item {id_ouvidoria} foi excluído com sucesso!")
        elif menu == '2':
            for mensagem in ouvidoria:
                indice += 1
                print(f'{indice} - {mensagem}')
            id_ouvidoria = int(input("Item da ouvidoria: "))
            if input('''Tem certeza?
    1 - Sim
    2 - Não
Escolha: ''') == '1':
                ouvidoria.pop(id_ouvidoria-1)
                print(f"O item {id_ouvidoria} foi excluído com sucesso!")
        elif menu == '3':
            menu = 5
            os.system('cls')
        else:
            os.system('cls')
            print("Opção inválida!")
            menu = 5
    elif menu == "3":
        os.system('cls')
        print("Visualizar ouvidorias")
        indice = 0
        menu = input('''1 - Elogio
2 - Reclamação
3 - Voltar ao menu
Escolha:''').strip()
        if menu == '1':
            if len(elogios) == 0:
                print('Lista de elogios vazia.')
            for mensagem in elogios:
                indice += 1
                print(f'{indice} - {mensagem}')
        elif menu == '2':
            if len(ouvidoria) == 0:
                print('Lista de críticas vazia.')
            for mensagem in ouvidoria:
                indice += 1
                print(f'{indice} - {mensagem}')
        elif menu == '3':
            menu = 5
            os.system('cls')
        else:
            os.system('cls')
            print("Opção inválida!")
            menu = 5
    elif menu == "0":
        if input('''Tem certeza?
    1 - Sim
    2 - Não
Escolha: ''') == '1':
            os.system('cls')
            print('Obrigado pela colaboração.')
        else:
            menu = 5
    else:
        os.system('cls')
        print("Opção inválida!")