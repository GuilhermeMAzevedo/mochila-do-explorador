# Testes automáticos das três versões.
#
# Cada versão é conferida de duas formas:
#   1. contra um gabarito com os valores ótimos esperados;
#   2. contra uma força bruta que testa todas as combinações de itens.
# Além do valor, conferimos se os itens escolhidos são válidos: não
# passam da capacidade e somam exatamente o valor informado.
#
# Para rodar: python testes.py

import unittest
from itertools import combinations

from dados import ITENS, CAPACIDADES
import versao_a
import versao_b
import versao_c

VERSOES = {
    "A": versao_a.resolver,
    "B": versao_b.resolver,
    "C": versao_c.resolver,
}

# Valores ótimos esperados para o conjunto obrigatório de 7 itens.
GABARITO = {6: 18, 10: 28, 15: 37}

# Exemplo do enunciado: 5 itens e W = 6. O enunciado marca 15 como ótimo,
# mas Lanterna + Barraca (peso 6, valor 16) e Lanterna + Faca + Cobertor
# (peso 6, valor 16) são melhores; a força bruta confirma que o ótimo é 16.
ITENS_EXEMPLO = ITENS[:5]
OTIMO_EXEMPLO = 16


def forca_bruta(itens, W):
    """Testa todas as 2^n combinações de itens e devolve o maior valor
    entre as que cabem na mochila. Serve como referência independente."""
    melhor = 0
    for tamanho in range(len(itens) + 1):
        for combinacao in combinations(itens, tamanho):
            peso = sum(item[1] for item in combinacao)
            valor = sum(item[2] for item in combinacao)
            if peso <= W and valor > melhor:
                melhor = valor
    return melhor


class TestMochila(unittest.TestCase):

    def conferir_solucao(self, itens, W, valor, escolhidos):
        """Verifica se a lista de itens escolhidos é uma solução válida."""
        # Cada item escolhido tem que vir da lista e aparecer uma vez só.
        for item in escolhidos:
            self.assertIn(item, itens)
        self.assertEqual(len(escolhidos), len(set(escolhidos)))
        # Os itens não podem passar da capacidade...
        self.assertLessEqual(sum(item[1] for item in escolhidos), W)
        # ...e têm que somar exatamente o valor informado.
        self.assertEqual(sum(item[2] for item in escolhidos), valor)

    def test_gabarito(self):
        """As três versões acertam os valores esperados para W = 6, 10 e 15."""
        for W in CAPACIDADES:
            for nome, resolver in VERSOES.items():
                with self.subTest(versao=nome, W=W):
                    valor, escolhidos = resolver(ITENS, W)
                    self.assertEqual(valor, GABARITO[W])
                    self.conferir_solucao(ITENS, W, valor, escolhidos)

    def test_exemplo_do_enunciado(self):
        """Com os 5 itens do exemplo e W = 6, o ótimo é 16."""
        self.assertEqual(forca_bruta(ITENS_EXEMPLO, 6), OTIMO_EXEMPLO)
        for nome, resolver in VERSOES.items():
            with self.subTest(versao=nome):
                valor, escolhidos = resolver(ITENS_EXEMPLO, 6)
                self.assertEqual(valor, OTIMO_EXEMPLO)
                self.conferir_solucao(ITENS_EXEMPLO, 6, valor, escolhidos)

    def test_forca_bruta(self):
        """As três versões batem com a força bruta em todas as
        capacidades de 0 a 25 (25 é a soma de todos os pesos)."""
        for W in range(26):
            esperado = forca_bruta(ITENS, W)
            for nome, resolver in VERSOES.items():
                with self.subTest(versao=nome, W=W):
                    valor, escolhidos = resolver(ITENS, W)
                    self.assertEqual(valor, esperado)
                    self.conferir_solucao(ITENS, W, valor, escolhidos)

    def test_casos_limite(self):
        """Mochila sem capacidade, lista vazia e capacidade negativa."""
        for nome, resolver in VERSOES.items():
            with self.subTest(versao=nome):
                self.assertEqual(resolver(ITENS, 0), (0, []))
                self.assertEqual(resolver([], 10), (0, []))
                with self.assertRaises(ValueError):
                    resolver(ITENS, -1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
