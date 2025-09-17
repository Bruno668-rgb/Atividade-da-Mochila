import HC
import AnaliseSimula
import AlgoritmoGen
import config
import AtividadeBonus
def main():
    print("Comparação dos algoritmos para o problema da mochila")

    #Aqui será executado o monte carlo
    HC_stats = AtividadeBonus.monte_carlo(HC.HC, 100)
    AnaliseSimula_stats = AtividadeBonus.monte_carlo(AnaliseSimula.anilese_simulacao, 100)
    AlgoritmoGen_stats =  AtividadeBonus.monte_carlo(AlgoritmoGen.algoritmoGen, 100)

    #Mostra o resultado de cada algoritmo
    def exibir_resultado(nome, stats):
        print(f"\n----> {nome} <----")
        print(f"Média dos valores:{stats['media']:.2f}")
        print(f"Melhor valor encontrado:{stats['melhor']}")
        print(f"Número de soluções distintas:{stats['numeros_distintos']}")
        print("Soluções mais frequentes:")
        for solucao, freq in stats['mais_frequentes']:
            itens_escolhidos = [i+1 for i, bit in enumerate(solucao) if bit == 1]
            print(f"   - Itens {itens_escolhidos} | Frequência: {freq} vezes")
    
    #Essa parte deixa mais legivel aos olhos do usuario
    exibir_resultado("Hill Climbing", HC_stats)
    exibir_resultado("Simulated Annealing", AnaliseSimula_stats)
    exibir_resultado("Algoritmo Genético", AlgoritmoGen_stats)

    #Aqui será realizado a comparação final
    print("Comparação final")

    #Melhor resultado global
    melhores = {
        "Hill Climbing": HC_stats["melhor"],
        "Simulated Annealing": AnaliseSimula_stats["melhor"],
        "Algoritmo Genético": AlgoritmoGen_stats["melhor"]
    }
    print("Melhor resultado global:", max(melhores, key=melhores.get))

    #Consistência
    variacoes = {
        "Hill Climbing": HC_stats["melhor"] - HC_stats["media"],
        "Simulated Annealing": AnaliseSimula_stats["melhor"] - AnaliseSimula_stats["media"],
        "Algoritmo Genético": AlgoritmoGen_stats["melhor"] - AlgoritmoGen_stats["media"]
    }
    print("Mais consistente:", min(variacoes, key=variacoes.get))

    #Diversidade
    Diversidade = {
        "Hill Climbing": HC_stats["numeros_distintos"],
        "Simulated Annealing": AnaliseSimula_stats["numeros_distintos"],
        "Algoritmo Genético": AlgoritmoGen_stats["numeros_distintos"]
    }
    print("Maior diversidade:", max(Diversidade, key=Diversidade.get))
    
if __name__ == "__main__":
     main()