# Parte 1: Análise do Problema

**Por que esse problema pode ser resolvido por programação dinâmica?**

A programação dinâmica se aplica a problemas com duas propriedades:
subestrutura ótima e subproblemas sobrepostos. A mochila do explorador
tem as duas.

## 1. Cada decisão gera um problema menor do mesmo tipo

Numeramos os itens de 1 a n, cada um com peso p_i e valor v_i, e
definimos OPT(i, w) como o maior valor possível usando só os itens
1 a i numa mochila de capacidade w. Como um item não pode ser
fracionado, para o item i só existem duas escolhas:

- deixá-lo para trás: resta resolver OPT(i - 1, w);
- levá-lo, se p_i <= w: ganhamos v_i e resta resolver OPT(i - 1, w - p_i).

Isso dá a recorrência:

    OPT(0, w) = 0
    OPT(i, w) = OPT(i - 1, w)                                  se p_i > w
    OPT(i, w) = max( OPT(i - 1, w), v_i + OPT(i - 1, w - p_i) )  caso contrário

A resposta do problema é OPT(n, W).

## 2. Subestrutura ótima

A solução ótima é formada por soluções ótimas de subproblemas. Suponha
que a melhor mochila para (i, w) leva o item i. Então os outros itens
escolhidos precisam formar a melhor mochila possível para
(i - 1, w - p_i). Se não formassem, poderíamos trocá-los pela melhor
escolha desse subproblema, manter o item i e obter um valor total maior
sem passar da capacidade w, o que contradiz a otimalidade. O mesmo
raciocínio vale quando o item i fica de fora. Por isso a recorrência
sempre encontra o ótimo.

## 3. Subproblemas sobrepostos

A recursão direta testa as 2^n combinações de itens, mas caminhos de
decisão diferentes levam ao mesmo subproblema. Com os itens do trabalho
e W = 6, decidindo os itens na ordem da tabela:

- levar a Barraca (peso 4) e deixar Lanterna, Faca e Cobertor;
- levar a Faca (peso 1) e o Cobertor (peso 3) e deixar Lanterna e Barraca.

Os dois caminhos chegam ao mesmo subproblema: escolher entre Cantil,
Mapa e Corda com capacidade restante 2. A recursão ingênua resolve esse
subproblema duas vezes, e as repetições crescem exponencialmente com n.

Porém, existem apenas (n + 1) x (W + 1) subproblemas distintos, um para
cada par (i, w). Guardando cada resposta na primeira vez em que é
calculada, numa memória (top-down) ou numa tabela (bottom-up), cada
subproblema é resolvido uma única vez.

## 4. Consequência para a complexidade

- Recursão ingênua: O(2^n) de tempo.
- Programação dinâmica: O(n x W) de tempo e de espaço.

Com n = 30 e W = 100, por exemplo, a recursão ingênua pode examinar mais
de 1 bilhão de combinações, enquanto a programação dinâmica resolve
31 x 101 = 3.131 subproblemas. A complexidade O(n x W) é
pseudopolinomial: depende do valor numérico de W, e não só da
quantidade de itens.

## 5. Por que uma estratégia gulosa não resolve

Como os itens não podem ser fracionados, escolher sempre o item com
maior valor por unidade de peso não garante o ótimo. No exemplo do
enunciado (5 itens, W = 6), o guloso leva Faca e Lanterna (3,0 de valor
por peso), não consegue encaixar a Barraca, leva o Cantil e termina com
peso 5 e valor 14, enquanto o ótimo é 16 (Lanterna + Barraca, peso 6;
o enunciado marca 15, mas uma busca por todas as combinações confirma
16). Com os 7 itens e W = 15, o
guloso chega a 35 em vez de 37: ele leva o Cobertor e fica sem espaço
para a Corda. É preciso considerar as combinações, e a programação
dinâmica faz isso sem repetir trabalho.