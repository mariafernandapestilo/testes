from caixa import sacar
import pytest

def test_saque_380():
    assert sacar(380) == {100: 3, 50: 1, 20: 1, 10: 1}

def test_saque_30():
    assert sacar(30) == {20: 1, 10: 1}

def test_valor_invalido():
    with pytest.raises(ValueError):
        sacar(35)

def test_valor_zero():
    with pytest.raises(ValueError):
        sacar(0)

def test_valor_negativo():
    with pytest.raises(ValueError):
        sacar(-10)