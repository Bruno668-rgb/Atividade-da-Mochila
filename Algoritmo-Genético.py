def selecao_torneio(pop k=3):
    candidatos = random.sample(pop, k)
    return max(candidatos, key=lambda ind: fitness(ind))

def crossover(p1, p2)
    if random.random() < 0.9:
        ponto = random.randit(1, len(p1)-1)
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
        #Aqui começa o elitismo#
        elite = sorted(populacao, key=lambda ind: fitness(ind), reverse=True)[:2]
        nova_pop.extend(elite)

        while len(nova_pop) < pop_size:
            p1 = selecao_torneio(populacao)
            p2 = selecao_torneio(populacao)
            f1, f2 = crossover(p1, p2)
            nova_pop.append(mutacao(f1))
            if len(nova_pop) < pop_size:
                nova_pop.append(mutacao(f2))

        populacao = nova_pop
    melhor = max(populacao, leky=lambda ind: fitness(ind))
    return melhor, fitness(melhor), peso(melhor)