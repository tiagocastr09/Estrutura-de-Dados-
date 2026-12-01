import random
from pilha import Pilha

LIVRE, PAREDE, VISITADA, BECO = 0, 1, 2, 3

def cria(n):
    # Cria o labirinto inicialmente com paredes
    L = [[PAREDE] * (n + 1) for i in range(n + 1)]
    for i in range(2, n):
        for j in range(2, n):
            if random.randrange(3) == 0:
                L[i][j] = PAREDE
            else:
                L[i][j] = LIVRE

    L[2][2] = LIVRE
    L[n - 1][n] = LIVRE
    return L

def sai(L):
    n = len(L) - 1
    i = 2
    j = 2
    P = Pilha()
    while True:
        L[i][j] = VISITADA

        if L[i][j + 1] == LIVRE:
            P.empilhar(i * 100 + j)
            j += 1

        elif L[i + 1][j] == LIVRE:
            P.empilhar(i * 100 + j)
            i += 1

        elif L[i][j - 1] == LIVRE:
            P.empilhar(i * 100 + j)
            j -= 1

        elif L[i - 1][j] == LIVRE:
            P.empilhar(i * 100 + j)
            i -= 1

        elif P.vazia():
            return False

        else:
            L[i][j] = BECO
            k = P.desempilhar()
            i = k // 100
            j = k % 100

        if i == n - 1 and j == n:
            return True
