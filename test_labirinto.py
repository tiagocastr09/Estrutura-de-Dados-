import random
from labirinto import LIVRE, PAREDE, VISITADA, BECO, cria, sai
from pilha import Pilha


def monta(linhas):
    """'#' = parede, '.' = livre. A 1a linha de texto e a linha 1."""
    L = cria(len(linhas))
    for i in range(len(linhas)):
        for j in range(len(linhas)):
            L[i + 1][j + 1] = PAREDE if linhas[i][j] == "#" else LIVRE
    return L


COM_BECO = ["#####",
            "#..##",      # (2,3) e um beco
            "#.###",
            "#....",      # (4,5) e a saida
            "#####"]

SEM_SAIDA = ["#####",
             "#..##",
             "#.###",
             "#.#..",     # a saida existe, mas esta isolada
             "#####"]

def test_pilha_ordem_lifo():
    p = Pilha()
    p.empilhar(1)
    p.empilhar(2)
    assert p.desempilhar() == 2
    assert p.desempilhar() == 1
    assert p.vazia()

def test_cria_bordas_parede_e_entrada_saida_livres():
    random.seed(1)
    L = cria(10)
    for k in range(1, 11):
        assert L[1][k] == PAREDE and L[10][k] == PAREDE and L[k][1] == PAREDE
    assert L[2][2] == LIVRE
    assert L[9][10] == LIVRE


def test_sai_acha_a_saida_e_marca_o_beco():
    L = monta(COM_BECO)
    assert sai(L) is True
    assert L[2][3] == BECO
    assert L[4][4] == VISITADA


def test_sai_sem_saida_devolve_false():
    assert sai(monta(SEM_SAIDA)) is False


def test_labirinto_aleatorio_acaba_achando_saida():
    random.seed(2)
    L = cria(15)
    while not sai(L):
        L = cria(15)
    assert L[14][14] == VISITADA      # chegou ao lado da saida (14, 15)
