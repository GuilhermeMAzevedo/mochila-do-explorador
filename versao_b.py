# Versão B: programação dinâmica top-down (memoização).
#
# Usa a mesma recursão da versão A, mas guarda o resultado de cada
# subproblema (i, w) num dicionário (memo). Quando o mesmo subproblema
# aparece de novo, a resposta é lida da memória em vez de recalculada.
# Existem no máximo (n + 1) x (W + 1) subproblemas: tempo e espaço O(n x W).


def resolver(itens, W):
    """Resolve a mochila 0/1 por recursão com memoização.

    itens: lista de tuplas (nome, peso, valor).
    W: capacidade da mochila.
    Retorna (valor_maximo, lista_dos_itens_escolhidos).
    """
    if W < 0:
        raise ValueError("a capacidade W não pode ser negativa")

    def melhor(i, w, memo):
        """Devolve (valor, itens) da melhor mochila usando só os i
        primeiros itens com capacidade w, ou seja, OPT(i, w).

        memo: dicionário em que memo[(i, w)] guarda a resposta de cada
        subproblema já resolvido, no formato (valor, itens).
        """
        # Caso base: sem itens para escolher, o valor é 0 e a mochila fica vazia.
        if i == 0:
            return 0, []

        # Se esse subproblema já foi resolvido, reaproveita a resposta
        # guardada em vez de calcular tudo de novo.
        if (i, w) in memo:
            return memo[(i, w)]

        nome, peso, valor = itens[i - 1]  # o item i está na posição i - 1 da lista

        # Opção 1: deixar o item i para trás e resolver o resto com a mesma capacidade.
        valor_sem_item, escolhidos_sem_item = melhor(i - 1, w, memo)

        # Opção 2: levar o item i, se ele couber. Ganhamos o valor dele e
        # resolvemos os itens anteriores com a capacidade que sobra.
        if peso <= w:
            valor_resto, escolhidos_resto = melhor(i - 1, w - peso, memo)
            valor_com_item = valor + valor_resto

            # Fica com a melhor das duas opções. Se levar compensar, guarda
            # esse resultado na memória antes de devolver. O item i entra no
            # fim da lista, mantendo a ordem original dos itens.
            if valor_com_item > valor_sem_item:
                memo[(i, w)] = (valor_com_item, escolhidos_resto + [itens[i - 1]])
                return memo[(i, w)]

        # O item não coube, ou levá-lo não compensou: a melhor escolha é
        # deixar. Guarda o resultado na memória antes de devolver.
        memo[(i, w)] = (valor_sem_item, escolhidos_sem_item)
        return memo[(i, w)]

    # O problema completo é OPT(n, W): todos os itens e a capacidade total.
    # A memória começa vazia ({}) e é preenchida ao longo da recursão.
    return melhor(len(itens), W, {})
