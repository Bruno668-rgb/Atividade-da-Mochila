from HC import fitness, reparar, vizinhos, pesoTotal
from config import itens, CAPACIDADE
import random
def selecao_torneio(pop, k=3):
    candidatos = random.sample(pop, k)
    return max(candidatos, key=lambda ind: fitness(ind))

def crossover(p1, p2):
    if random.random() < 0.9:
        ponto = random.randint(1, len(p1)-1)
        filho1 = p1[:ponto] + p2[ponto:]
        filho2 = p2[:ponto] + p1[ponto:]
        return reparar(filho1), reparar(filho2)
    return p1[:], p2[:]

def mutacao(ind):
    for i in range(len(ind)):
        if random.random() < 0.02:
            ind[i] = 1 - ind[i]
    return reparar(ind)

def algoritmoGen():
    pop_size, geracoes = 50,120
    populacao = [[random.choice([0,1]) for _ in range(len(itens))] for _ in range(pop_size)]
    populacao = [reparar(ind) for ind in populacao]

    for _ in range(geracoes):
        nova_pop = []
        #Aqui começa o elitismo, onde se mantém o melher indivíduo#
        melhor = max(populacao, key=lambda ind: fitness(ind))
        nova_pop.append(melhor)

        # Gerar novos indivíduos
        while len(nova_pop) < pop_size:
            p1 = selecao_torneio(populacao)
            p2 = selecao_torneio(populacao)
            f1, f2 = crossover(p1, p2)
            f1 = mutacao(f1)
            f2 = mutacao(f2)
            nova_pop.extend([f1, f2])

        populacao = nova_pop[:pop_size]  # garantir que não passe do limite

    melhor = max(populacao, key=lambda ind: fitness(ind))
    return melhor, fitness(melhor), pesoTotal(melhor)