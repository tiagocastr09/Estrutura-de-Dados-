
from lista_ligada import ListaLigada

class Fila:

    def __init__(self):
        self.fila = ListaLigada()

    def enqueue(self, item):
        self.fila.adicionar(item)

    def dequeue(self):
        return self.fila.remover_inicio()

    def peek(self):
        return self.fila.obter(0)

    def isEmpty(self):
        return self.fila.vazia()

    def size(self):
        return self.fila.tamanho

    def __str__(self):
        return str(self.fila)
