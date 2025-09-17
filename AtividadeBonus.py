import random
from collections import Counter

def monte_carlo(algoritmo, n_execucoes=100):
    resultados = []
    solucoes = []

    for _ in range(n_execucoes):
        #Realiza a captura de 3 valores sendo eles: solucao, valor, peso
        solucao, valor, _ = algoritmo ()
        resultados.append(valor)
        solucoes.append(tuple(solucao)) #------> Armazena o valor para usa-lo no Counter

#Estatísticas
    media = sum(resultados) / len(resultados)
    melhor = max(resultados)
    contagem_solucoes = Counter(solucoes)
    num_solucoes_distintas = len(contagem_solucoes)
    mais_frequentes =  contagem_solucoes.most_common(3) #Seleciona os 3 mais comuns

    return {
        "media": media,
        "melhor": melhor,
        "numeros_distintos": num_solucoes_distintas,
        "mais_frequentes": mais_frequentes
    }