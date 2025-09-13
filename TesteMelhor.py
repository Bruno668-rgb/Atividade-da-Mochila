import HC
import AnaliseSimula
import AlgoritmoGen

def main():
    print("Comparação dos algoritimos para ver o melhor")

    #Aqui será executado o Hill Climbing(HC)#
    solucao_HC, valor_HC, peso_HC = HC.HC()
    print("\n-----> HILL CLIMBING <-------")
    print("Itens escolhidos:", solucao_HC)
    print("Valor total:R$ ", valor_HC)
    print("Peso total:", peso_HC)

    #Aqui será executado o Simulated Annealing
    solucao_AnaliseSimula, valor_AnaliseSimula, peso_AnaliseSimula = AnaliseSimula.anilese_simulacao()
    print("\n-------> Simulated Annealing <------")
    print("Itens escolhidos:", solucao_AnaliseSimula)
    print("Valor total:R$ ", valor_AnaliseSimula)
    print("Peso total", peso_AnaliseSimula) 

    #Aqui será executado o Algoritmo Genético
    solucao_AlgoritmoGen, valor_AlgoritmoGen, peso_AlgoritmoGen = AlgoritmoGen.algoritmoGen()
    print("\n------> Algoritmo Genético <-------")
    print("Itens escolhidos:", solucao_AlgoritmoGen)
    print("Valor total:R$ ", valor_AlgoritmoGen)
    print("Peso total", peso_AlgoritmoGen)

    #Aqui será realizada a comparação final
    resultados = {
        "Hill Climbing": valor_HC,
        "Simulated Annealing": valor_AnaliseSimula,
        "Algoritmo Genético": valor_AlgoritmoGen
    } 
    melhor = max(resultados, key=resultados.get)
    print("\nO melhor método foi:", melhor, "com o valor:", resultados[melhor])

if __name__ == "__main__":
    main()