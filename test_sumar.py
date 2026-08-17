from sumar import sumar


def test_sumar_positivos():
    assert sumar(2, 3) == 5


def test_sumar_negativos():
    assert sumar(-1, -1) == -2


def test_sumar_con_cero():
    assert sumar(5, 0) == 5
