# Versão C: programação dinâmica bottom-up (tabulação).
#
# Em vez de partir do problema inteiro e descer pela recursão, montamos uma
# tabela começando pelos menores subproblemas e subindo até a resposta final.
# Cada subproblema (i, w) é calculado uma única vez: tempo e espaço O(n x W).


def resolver(itens, W):
    """Resolve a mochila 0/1 por tabulação.

    itens: lista de tuplas (nome, peso, valor).
    W: capacidade da mochila.
    Retorna (valor_maximo, lista_dos_itens_escolhidos).
    """
    if W < 0:
        raise ValueError("a capacidade W não pode ser negativa")

    n = len(itens)

    # tabela[i][w] = maior valor possível usando só os i primeiros itens
    # numa mochila de capacidade w (é o OPT(i, w) da análise).
    # A linha 0 (nenhum item) e a coluna 0 (capacidade zero) valem 0,
    # que são os casos base; por isso a tabela já começa toda zerada.
    tabela = [[0] * (W + 1) for _ in range(n + 1)]

    # Preenche a tabela linha por linha: a linha i só depende da linha i - 1,
    # que já foi calculada quando chegamos nela.
    for i in range(1, n + 1):
        nome, peso, valor = itens[i - 1]  # o item i está na posição i - 1 da lista
        for w in range(W + 1):
            # Opção 1: deixar o item i para trás.
            # O melhor valor é o mesmo de antes, sem esse item.
            tabela[i][w] = tabela[i - 1][w]

            # Opção 2: levar o item i, se ele couber na capacidade w.
            # Ganhamos o valor dele e sobra w - peso para os itens anteriores.
            if peso <= w:
                levando = valor + tabela[i - 1][w - peso]
                # Fica com a melhor das duas opções.
                if levando > tabela[i][w]:
                    tabela[i][w] = levando

    # Reconstrução da solução: percorremos a tabela de trás para frente
    # para descobrir quais itens foram levados.
    escolhidos = []
    w = W
    for i in range(n, 0, -1):
        # Se o valor mudou ao incluir o item i, é porque ele foi levado
        # (sem ele, o melhor valor seria tabela[i - 1][w]).
        if tabela[i][w] != tabela[i - 1][w]:
            item = itens[i - 1]
            escolhidos.append(item)
            # Descontamos o peso do item e seguimos com a capacidade restante.
            w -= item[1]

    # Os itens foram encontrados do último para o primeiro; invertemos
    # para mostrá-los na mesma ordem da lista original.
    escolhidos.reverse()

    # A resposta do problema completo fica na última célula: OPT(n, W).
    return tabela[n][W], escolhidos
