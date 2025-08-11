class ListaEstatica:
    def __init__(self, tamanho):            #Dunder __init__
        self.array=[None]*tamanho           #tamanho 
        self.qtde = 0
        self.tamanho = tamanho
    
    def adicionar(self, valor):
        if not self.isfull(): 
            self.array[self.qtde] = valor
            self.qtde += 1
        else:
            print('Limite Excedido')

    def exibir(self):
        for i in range(self.qtde):
            print(self.array[i])

    def isfull(self):
        if (self.qtde == self.tamanho):
            return True
        else:
            return False    

    def removerpori(self, indice):
        if (indice < self.qtde):
            for i in range(indice, self.qtde-1):
                self.array[i] = self.array[i+1]
            self.qtde -= 1

    def removeporv(self, valor):
        encontrou = False

        for i in range(self.qtde):
            if self.array[i] == valor:
                encontrou = True
                self.removerpori(i)
                break

        if not encontrou:
            print(f"O valor {valor} não foi encontrado")

                               
