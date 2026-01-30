from mayor import mayor

def test_numeros_distintos():
    """Comprueba números distintos"""
    assert mayor(5, 3) == 5
    assert mayor(2, 8) == 8

def test_numeros_iguales():
    """Comprueba números iguales"""
    assert mayor(5, 5) == 5
    assert mayor(-3, -3) == -3

def test_numeros_negativos():
    """Comprueba números negativos"""
    assert mayor(-5, -3) == -3
    assert mayor(-10, -20) == -10

def test_negativo_y_positivo():
    """Bonus: comprueba mezcla de negativos y positivos"""
    assert mayor(-5, 5) == 5
    assert mayor(0, -1) == 0
