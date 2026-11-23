
from fila import Fila

fila = Fila()

fila.enqueue("A")
fila.enqueue("B")
fila.enqueue("C")

print("Fila:", fila)

print("Primeiro elemento:", fila.peek())

print("Elemento removido:", fila.dequeue())

print("Fila após remoção:", fila)

print("A fila está vazia?", fila.isEmpty())

print("Tamanho da fila:", fila.size())
