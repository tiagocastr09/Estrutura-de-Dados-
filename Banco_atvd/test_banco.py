import random
from fila import Fila
from banco import cliente_chegou, transacao, simula

def sempre_chega():
    return True

def nunca_chega():
    return False

def de_5_segundos():
    return 5

def test_fila_ordem_fifo():
    f = Fila()
    f.enqueue(1)
    f.enqueue(2)
    assert f.dequeue() == 1
    assert f.dequeue() == 2
    assert f.isEmpty()

def test_cliente_chegou_devolve_true_ou_false():
    assert cliente_chegou() in (True, False)

def test_transacao_so_devolve_60_90_ou_120():
    for i in range(100):
        assert transacao() in (60, 90, 120)

def test_sem_clientes_ninguem_e_atendido():
    t, media, extra = simula(fim=10, chegou=nunca_chega)
    assert t == 0 and media == 0 and extra == 0

def test_cliente_atendido_na_hora_nao_espera():
    t, media, extra = simula(fim=1, chegou=sempre_chega, sorteia=de_5_segundos)
    assert t == 1 and media == 0 and extra == 0

def test_com_um_guiche_o_segundo_cliente_espera():
   
    t, media, extra = simula(fim=2, guiches=1, chegou=sempre_chega, sorteia=de_5_segundos)
    assert t == 2
    assert abs(media - (4 / 60) / 2) < 0.0001
    assert abs(extra - 4 / 60) < 0.0001        

def test_com_tres_guiches_ninguem_espera():
    t, media, extra = simula(fim=2, guiches=3, chegou=sempre_chega, sorteia=de_5_segundos)
    assert t == 2 and media == 0

def test_simulacao_completa_tem_resultados_coerentes():
    random.seed(10)
    t, media, extra = simula()
    assert t > 0 and media >= 0 and extra >= 0
