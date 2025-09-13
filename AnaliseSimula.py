#Simulated Annealing
import random
import math
from HC import fitness, reparar, vizinhos, pesoTotal
from config import itens, CAPACIDADE

def anilese_simulacao():
    Temp = 50.0
    TempMin = 0.1
    alpha = 0.95
    passosTemp = 30

    solucao = [random.choice([0,1]) for _ in range(len(itens))]
    solucao = reparar(solucao)
    melhor = fitness(solucao)

    while Temp > TempMin:
        for _ in range(passosTemp):
            viz = random.choice(vizinhos(solucao))
            delta = fitness(viz) - fitness(solucao)

            if delta > 0 or random.random() < math.exp(delta / Temp):
                solucao = viz[:]
                if fitness(solucao) > melhor:
                    melhor = fitness(solucao)
        Temp *= alpha
    return solucao, melhor, pesoTotal(solucao)