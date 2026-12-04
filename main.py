# Programa principal: roda as três versões sobre os mesmos dados e
# confere se todas encontram o mesmo valor máximo.

from dados import ITENS, CAPACIDADES
import versao_a
import versao_b
import versao_c

# Lista das versões a testar: (nome para exibir, função que resolve).
# Todas as funções recebem (itens, W) e devolvem (valor, itens_escolhidos),
# então podem ser chamadas do mesmo jeito no laço abaixo.
VERSOES = [
    ("Versão A (recursão ingênua)", versao_a.resolver),
    ("Versão B (top-down com memoização)", versao_b.resolver),
    ("Versão C (bottom-up com tabulação)", versao_c.resolver)
]


def imprimir_resultado(nome_versao, W, valor, escolhidos):
    """Mostra o valor ótimo, os itens escolhidos e o peso total ocupado."""
    # Cada item é uma tupla (nome, peso, valor).
    nomes = ", ".join(item[0] for item in escolhidos)
    peso_total = sum(item[1] for item in escolhidos)
    print(nome_versao)
    print(f"  Valor ótimo: {valor}")
    print(f"  Itens escolhidos: {nomes}")
    print(f"  Peso total: {peso_total} de {W}")


def main():
    # Testa cada capacidade pedida no enunciado (W = 6, 10 e 15).
    for W in CAPACIDADES:
        print(f"===== Capacidade W = {W} =====")

        # Guarda o valor encontrado por cada versão para comparar depois.
        valores = []
        for nome_versao, resolver in VERSOES:
            valor, escolhidos = resolver(ITENS, W)
            imprimir_resultado(nome_versao, W, valor, escolhidos)
            valores.append(valor)

        # Se o conjunto dos valores tem um único elemento, as três versões
        # concordaram. Os itens escolhidos podem variar quando há empate,
        # mas o valor máximo tem que ser o mesmo.
        if len(set(valores)) == 1:
            print("OK: as três versões encontraram o mesmo valor máximo.")
        else:
            print(f"ERRO: as versões deram valores diferentes: {valores}")
        print()


# Só executa os testes quando o arquivo é rodado diretamente
# (python main.py), e não quando é importado por outro módulo.
if __name__ == "__main__":
    main()
