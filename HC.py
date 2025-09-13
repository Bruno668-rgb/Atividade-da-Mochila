import random
from config import itens, CAPACIDADE
#Lista de todos os itens ambos com seus valores e pesos;

itens=[
    (60, 10), (100, 20), (120, 30), (90, 15), (30, 5),
    (70, 12), (40, 7), (160, 25), (20, 3), (50, 9),
    (110, 18), (85, 14), (95, 16), (200, 28), (55, 6)
    ]

CAPACIDADE = 50
def fitness(solucao):
    valor, peso= 0, 0
    for i in range(len(solucao)):
        if solucao[i] == 1:
            valor += itens[i][0]
            peso += itens[i][1]
        if peso > CAPACIDADE:
            return 0
    return valor
    
def pesoTotal(solucao):
    return sum(itens[i][1] for i in range(len(solucao)) if solucao[i] == 1) #Este for i in range (len(...)) --> Ele serve como um loop que percorre todos os itens que estão sendo declarados como sulucao#

def reparar(solucao):
#Remove os itens até eles respeitarem a capacidade (itens aleatorios)#
    while pesoTotal(solucao) > CAPACIDADE:
        idx = random.choice([i for i in range(len(solucao)) if solucao[i] == 1]) 
        solucao[idx] = 0
    return solucao

def vizinhos(solucao):
    viz = []
    for i in range(len(solucao)):  
        nova = solucao[:]
        nova[i] = 1 - nova[i]
        if pesoTotal(nova) <= CAPACIDADE:
            viz.append(nova)
    return viz 

#Aqui mostra a melhor solucao para o problema da mochila#
def HC():
    solucao = [random.choice([0,1]) for _ in range(len(itens))]
    solucao = reparar(solucao)
    melhor = fitness(solucao)

    interacoes = 0
    while interacoes < 300:
        encontrado = False
        for v in vizinhos(solucao):
            f = fitness(v)
            if f > melhor:
                solucao = v 
                melhor = f
                encontrado = True
                break
        if not encontrado:
            break
        interacoes += 1
    return solucao, melhor, pesoTotal(solucao)
    
#Parte de teste mostra os melhores resultados#
solucao, valor, peso = HC()
print("Melhor solução encontrada:", solucao)
print("Valor total:", valor)
print("Peso total:", peso)

print("\nItens escolhidos:")
for i in range(len(solucao)):
        if solucao[i] == 1:
            print(f"Item {i+1} -> Valor: {itens[i][0]}, peso: {itens[i][1]}")