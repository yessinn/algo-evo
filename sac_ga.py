# sac a dos - algorithme genetique
# individu = liste de 0 w 1 (1 ya3ni el objet da5el el sac)
import random

poids = [12, 2, 1, 1, 4, 7, 3, 5]
valeurs = [4, 2, 1, 2, 10, 8, 5, 6]
capacite = 15
nombre_objets = len(poids)


def poids_total(solution):
    return sum(poids[objet] * solution[objet] for objet in range(nombre_objets))


def fitness(solution):
    # ken el sac t3adda el capacite, el solution ma tsla7ch -> fitness 0
    if poids_total(solution) > capacite:
        return 0
    return sum(valeurs[objet] * solution[objet] for objet in range(nombre_objets))


def selection_roulette(population, liste_fitness):
    # roulette : kol individu 3andou part 3la 9ad el fitness mta3ou
    somme_fitness = sum(liste_fitness)
    if somme_fitness == 0:
        # el kol 3andhom 0 -> nekhou wa7ed bel hasard
        return random.choice(population)
    tirage = random.uniform(0, somme_fitness)   # nlansiw el boule
    cumul = 0
    for indice in range(len(population)):
        cumul += liste_fitness[indice]
        if cumul >= tirage:
            return population[indice]
    return population[-1]


taille_population = 20
nombre_generations = 100
probabilite_croisement = 0.8
probabilite_mutation = 0.1

population = []
for individu in range(taille_population):
    population.append([random.randint(0, 1) for objet in range(nombre_objets)])

for generation in range(nombre_generations):
    # n7asbou el fitness mara wa7da bark l generation lkol
    population.sort(key=lambda individu: -fitness(individu))   # men a7sen l a5yeb
    liste_fitness = [fitness(individu) for individu in population]

    # elitisme : el zouz a7sen individus ya3dou direct lel generation jaya
    nouvelle_population = [population[0][:], population[1][:]]
    while len(nouvelle_population) < taille_population:
        # selection b roulette
        parent1 = selection_roulette(population, liste_fitness)
        parent2 = selection_roulette(population, liste_fitness)

        # croisement a un point
        if random.random() < probabilite_croisement:
            point_coupure = random.randint(1, nombre_objets - 1)
            enfant1 = parent1[:point_coupure] + parent2[point_coupure:]
            enfant2 = parent2[:point_coupure] + parent1[point_coupure:]
        else:
            enfant1 = parent1[:]
            enfant2 = parent2[:]

        # mutation : n9albou el bit (0 -> 1 w 1 -> 0)
        for enfant in (enfant1, enfant2):
            for objet in range(nombre_objets):
                if random.random() < probabilite_mutation:
                    enfant[objet] = 1 - enfant[objet]

        nouvelle_population.append(enfant1)
        if len(nouvelle_population) < taille_population:
            nouvelle_population.append(enfant2)
    population = nouvelle_population

meilleure_solution = max(population, key=fitness)
print("objets pris :", meilleure_solution)
print("valeur :", fitness(meilleure_solution), "| poids :", poids_total(meilleure_solution))
