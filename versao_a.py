# Versão A: recursão ingênua.
#
# Aplica diretamente a recorrência da análise: para cada item, testa
# deixá-lo e levá-lo, e fica com a melhor opção. Nenhum resultado é
# guardado, então o mesmo subproblema (i, w) pode ser recalculado muitas
# vezes. No pior caso examina as 2^n combinações: tempo O(2^n).


def resolver(itens, W):
    """Resolve a mochila 0/1 por recursão ingênua.

    itens: lista de tuplas (nome, peso, valor).
    W: capacidade da mochila.
    Retorna (valor_maximo, lista_dos_itens_escolhidos).
    """
    if W < 0:
        raise ValueError("a capacidade W não pode ser negativa")

    def melhor(i, w):
        """Devolve (valor, itens) da melhor mochila usando só os i
        primeiros itens com capacidade w, ou seja, OPT(i, w)."""
        # Caso base: sem itens para escolher, o valor é 0 e a mochila fica vazia.
        if i == 0:
            return 0, []

        nome, peso, valor = itens[i - 1]  # o item i está na posição i - 1 da lista

        # Opção 1: deixar o item i para trás e resolver o resto com a mesma capacidade.
        valor_sem_item, escolhidos_sem_item = melhor(i - 1, w)

        # Opção 2: levar o item i, se ele couber. Ganhamos o valor dele e
        # resolvemos os itens anteriores com a capacidade que sobra.
        if peso <= w:
            valor_resto, escolhidos_resto = melhor(i - 1, w - peso)
            valor_com_item = valor + valor_resto

            # Fica com a melhor das duas opções.
            if valor_com_item > valor_sem_item:
                # Os itens anteriores vêm antes na lista, então o item i
                # entra no fim, mantendo a ordem original.
                return valor_com_item, escolhidos_resto + [itens[i - 1]]

        # O item não coube, ou levá-lo não compensou: a melhor escolha é deixar.
        return valor_sem_item, escolhidos_sem_item

    # O problema completo é OPT(n, W): todos os itens e a capacidade total.
    return melhor(len(itens), W)
