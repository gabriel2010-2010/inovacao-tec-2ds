# teste-calculadora.py
"""Cada cenário tem um teste próprio e uma mensagem após a aprovação."""
import unittest
from calculadora import soma, subtrai, multiplica, divide


class TestCalculadora(unittest.TestCase):
    def confirmar(self, funcao, a, b, esperado):
        obtido = funcao(a, b)
        self.assertEqual(obtido, esperado)
        print(f"APROVADO: {funcao.__name__}({a}, {b}) -> {obtido}", flush=True)

    def test_01_soma_positivos(self):
        self.confirmar(soma, 1, 2, 3)

    def test_02_soma_sinais_opostos(self):
        self.confirmar(soma, -1, 1, 0)

    def test_03_soma_negativos(self):
        self.confirmar(soma, -1, -1, -2)

    def test_04_subtracao_positivos(self):
        self.confirmar(subtrai, 10, 5, 5)

    def test_05_subtracao_negativos(self):
        self.confirmar(subtrai, -1, -1, 0)

    def test_06_subtracao_com_zero(self):
        self.confirmar(subtrai, 0, 1, -1)

    def test_07_multiplicacao_positivos(self):
        self.confirmar(multiplica, 3, 7, 21)

    def test_08_multiplicacao_negativo(self):
        self.confirmar(multiplica, -1, 1, -1)

    def test_09_multiplicacao_zero(self):
        self.confirmar(multiplica, 0, 10, 0)

    def test_10_divisao_positivos(self):
        self.confirmar(divide, 10, 2, 5)

    def test_11_divisao_negativo(self):
        self.confirmar(divide, -10, 2, -5)

    def test_12_divisao_por_zero(self):
        with self.assertRaises(ValueError) as erro:
            divide(10, 0)
        self.assertEqual(str(erro.exception), "Não é possível dividir por zero.")
        print("APROVADO: divide(10, 0) recusada com ValueError e mensagem correta.",
              flush=True)


if __name__ == "__main__":
    unittest.main(verbosity=0)
