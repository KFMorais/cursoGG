elogios = []
sugestoes = ['diminuir o valor do café', 'por o açucar separado']
reclamacoes = ['café muito doce', 'muito caro o café']

opcao = 0

while opcao != 6:
    print('BEM VINDO AO NOSSO SISTEMA DE OUVIDORIA:')
    print('=' * 40)
    print('Digite: ')
    print('1) Para fazer um elogio')
    print('2) Para fazer uma sugestão')
    print('3) Para fazer uma reclamação')
    print('4) Para listar todas as manifestações')
    print('5) Para deletar alguma manifestação')
    print('6) Para finalizar o sistema')
    opcao = int(input('Digite sua opção: '))

    if opcao in [1, 2, 3, 4, 5, 6]:
        if opcao == 1:
            elogios.append(input('Digite seu elogio: '))
            print('Elogio cadastrado com sucesso!')
        elif opcao == 2:
            sugestoes.append(input('Digite sua sugestão: '))
            print('Sugestão cadastrada com sucesso!')
        elif opcao == 3:
            reclamacoes.append(input('Digite sua reclamação: '))
            print('Reclamação cadastrada com sucesso!')
        elif opcao == 4:
            if len(elogios) == 0 and len(sugestoes) == 0 and len(reclamacoes) == 0:
                print('Nenhuma manifestação foi encontrada')
            else:
                print('Elogios:')
                if len(elogios) == 0:
                    print("\nSem elógios cadastrados\n")
                else:
                    for i, e in enumerate(elogios):
                        print(f'{i + 1}) {e}')

                print('Sugestões:')
                if len(sugestoes) == 0:
                    print("\nSem sugestões cadastradas\n")
                else:
                    for i, s in enumerate(sugestoes):
                        print(f'{i + 1}) {s}')

                print('Reclamações:')
                if len(reclamacoes) == 0:
                    print("\nSem reclamações cadastradas\n")
                else:
                    for i, r in enumerate(reclamacoes):
                        print(f'{i + 1}) {r}')

        elif opcao == 5:
            opcao_excluir = 0
            while opcao_excluir != 4:
                print('\nQual o tipo de manifestação que você quer excluir?')
                print('1) Elogio')
                print('2) Sugestão')
                print('3) Reclamação')
                print('4) Voltar pro menu')
                opcao_excluir = int(input('Digite a opção: '))

                if opcao_excluir in [1, 2, 3, 4]:
                    if opcao_excluir == 1:
                        lista = elogios
                        tipo = 'Elogio'
                    elif opcao_excluir == 2:
                        lista = sugestoes
                        tipo = 'Sugestão'
                    elif opcao_excluir == 3:
                        lista = reclamacoes
                        tipo = 'Reclamação'
                    elif opcao_excluir == 4:
                        print('Voltando pro menu...\n')
                        break


                    if len(lista) == 0:
                        print(f'Sem {tipo.lower()}s cadastrados(as) para excluir.')
                    else:
                        print(f'{tipo}s:')
                        for i, item in enumerate(lista):
                            print(f'{i + 1}) {item}')
                        print('-' * 30)
                        id_excluir = int(input(f'Digite o id do(a) {tipo.lower()}: '))

                        if 1 <= id_excluir <= len(lista):
                            confirmacao = -1
                            while confirmacao not in [0, 1]:
                                print(f'Você tem certeza que quer excluir o(a) {tipo.lower()} de número {id_excluir}?')
                                confirmacao = int(input('Digite 1 para confirmar ou 0 para cancelar: '))
                                if confirmacao == 1:
                                    lista.pop(id_excluir - 1)
                                    print(f'{tipo} de número {id_excluir} excluído(a) com sucesso!')
                                elif confirmacao == 0:
                                    print('Cancelando a exclusão do item.')
                                else:
                                    print('Opção inválida!')
                        else:
                            print('ID inválido!')
                else:
                    print('Opção inválida!')
        elif opcao == 6:
            print('Obrigado por usar nosso sistema de ouvidoria!')
    else:
        print('Opção inválida, por favor tente novamente\n')