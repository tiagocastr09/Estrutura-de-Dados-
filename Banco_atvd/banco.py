import random
from fila import Fila


def cliente_chegou():
    return random.randrange(30) == 0          # 1 chance em 30 por segundo


def transacao():
    return random.choice([60, 90, 120])       # saque, deposito, pagamento


def simula(fim=14400, guiches=3, chegou=cliente_chegou, sorteia=transacao):
    g = [0] * guiches      # segundos que cada guiche ainda fica ocupado (0 = livre)
    F = Fila()             # guarda o horario em que cada cliente chegou
    c = 0                  # cronometro (segundos)
    t = 0                  # total de clientes atendidos
    e = 0                  # total de espera (minutos)
    while c < fim or not F.isEmpty():
        if chegou() and c < fim:                  # chegou um cliente?
            F.enqueue(c)
        for i in range(guiches):                  # guiche livre e fila com gente?
            if g[i] == 0 and not F.isEmpty():
                e = e + (c - F.dequeue()) / 60
                g[i] = sorteia()
                t += 1
        for i in range(guiches):                  # passou 1 segundo
            if g[i] > 0:
                g[i] -= 1
        c += 1
    if t == 0:
        return 0, 0, (c - fim) / 60
    return t, e / t, (c - fim) / 60    # atendidos, espera media (min), tempo extra (min)
