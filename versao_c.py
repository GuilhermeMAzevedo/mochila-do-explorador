def resolver(itens, W):
    if W < 0:
        raise ValueError("a capacidade W não pode ser negativa")
    
    n = len(itens)
    tabela = [[0] * (W + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        nome, peso, valor = itens[i - 1]  # o item i está na posição i - 1 da lista
        for w in range(W + 1):
            tabela[i][w] = tabela[i - 1][w]
            if peso <= w:
                levando = valor + tabela[i - 1][w - peso]
                if levando > tabela[i][w]:
                    tabela[i][w] = levando
    
    escolhidos = []
    w = W
    for i in range(n, 0, -1):
        if tabela[i][w] != tabela[i - 1][w]:
            item = itens[i - 1]
            escolhidos.append(item)
            w -= item[1]
            
    escolhidos.reverse()
    return tabela[n][W], escolhidos