
from lista_ligada import ListaLigada


class Fila:

    def __init__(self):
        self.fila = ListaLigada()

    def enqueue(self, item):
        """Adiciona um elemento ao final da fila."""
        self.fila.adicionar(item)

    def dequeue(self):
        """Remove e retorna o primeiro elemento da fila."""
        return self.fila.remover_inicio()

    def peek(self):
        """Retorna o primeiro elemento sem removê-lo."""
        return self.fila.obter(0)

    def isEmpty(self):
        """Verifica se a fila está vazia."""
        return self.fila.vazia()

    def size(self):
        """Retorna a quantidade de elementos da fila."""
        return self.fila.tamanho

    def __str__(self):
        return str(self.fila)
