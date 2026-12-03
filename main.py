from dados import ITENS, CAPACIDADES
import versao_a
import versao_b
import versao_c

VERSOES = [
    ("Versão A (recursão ingênua)", versao_a.resolver),
    ("Versão B (top-down com memoização)", versao_b.resolver),
    ("Versão C (bottom-up com tabulação)", versao_c.resolver)
]

def imprimir_resultado(nome_versao, W, valor, escolhidos):
    nomes = ", ".join(item[0] for item in escolhidos)
    peso_total = sum(item[1] for item in escolhidos)
    print(nome_versao)
    print(f"  Valor ótimo: {valor}")
    print(f"  Itens escolhidos: {nomes}")
    print(f"  Peso total: {peso_total} de {W}")
    
def main():
    for W in CAPACIDADES:
        print(f"===== Capacidade W = {W} =====")
        valores = []
        for nome_versao, resolver in VERSOES:
            valor, escolhidos = resolver(ITENS, W)
            imprimir_resultado(nome_versao, W, valor, escolhidos)
            valores.append(valor)
        
        if len(set(valores)) == 1:
            print("OK: as três versões encontraram o mesmo valor máximo.")
        else:
            print(f"ERRO: as versões deram valores diferentes: {valores}")
        print()
        
if __name__ == "__main__":
    main()