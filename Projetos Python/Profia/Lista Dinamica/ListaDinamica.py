class No:
    def __init__(self,dado):
        self.dado = dado
        self.prox = None

class ListaDinamica:
    def __init__(self):
        self.primeiro = None
    def adicionar(self, dado):
        if self.prox == None:
            self.primeiro = dado
        else:
            No_temp = self.primeiro
            while (No_temp.prox is not None):
                No_temp = No_temp.prox
            No_temp.prox = No(dado)

