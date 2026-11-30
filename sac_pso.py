# sac a dos - pso binaire
# el vitesse reelle, n3adiwha 3la sigmoide bech ta3tina proba eli el bit ywalli 1
import random
import math

poids = [12, 2, 1, 1, 4, 7, 3, 5]
valeurs = [4, 2, 1, 2, 10, 8, 5, 6]
capacite = 15
nombre_objets = len(poids)


def poids_total(solution):
    return sum(poids[objet] * solution[objet] for objet in range(nombre_objets))


def fitness(solution):
    if poids_total(solution) > capacite:
        return 0
    return sum(valeurs[objet] * solution[objet] for objet in range(nombre_objets))


def sigmoide(vitesse):
    return 1 / (1 + math.exp(-vitesse))


nombre_particules = 20
nombre_iterations = 100
inertie = 0.7
coefficient_personnel = 1.5
coefficient_social = 1.5

positions = []
vitesses = []
for particule in range(nombre_particules):
    positions.append([random.randint(0, 1) for objet in range(nombre_objets)])
    vitesses.append([0.0] * nombre_objets)

meilleures_positions_personnelles = [position[:] for position in positions]
meilleure_position_globale = max(positions, key=fitness)[:]

for iteration in range(nombre_iterations):
    for particule in range(nombre_particules):
        for objet in range(nombre_objets):
            hasard1 = random.random()
            hasard2 = random.random()
            vitesses[particule][objet] = (inertie * vitesses[particule][objet]
                + coefficient_personnel * hasard1 * (meilleures_positions_personnelles[particule][objet] - positions[particule][objet])
                + coefficient_social * hasard2 * (meilleure_position_globale[objet] - positions[particule][objet]))
            # el bit ywalli 1 b proba sigmoide(vitesse), sinon 0
            if random.random() < sigmoide(vitesses[particule][objet]):
                positions[particule][objet] = 1
            else:
                positions[particule][objet] = 0

        if fitness(positions[particule]) > fitness(meilleures_positions_personnelles[particule]):
            meilleures_positions_personnelles[particule] = positions[particule][:]
            if fitness(positions[particule]) > fitness(meilleure_position_globale):
                meilleure_position_globale = positions[particule][:]

print("objets pris :", meilleure_position_globale)
print("valeur :", fitness(meilleure_position_globale), "| poids :", poids_total(meilleure_position_globale))
