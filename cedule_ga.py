# ordonnancement (cedule) - algorithme genetique
# planification mta3 maintenance mta3 7 unites electriques 3la 4 intervalles
import random

# capacite de kol unite (mw) w demande fi kol intervalle
capacites = [20, 15, 35, 40, 15, 15, 10]
demandes = [80, 90, 65, 70]
capacite_totale = sum(capacites)
nombre_unites = len(capacites)
nombre_intervalles = len(demandes)

# les options possibles mta3 maintenance l kol unite
# unite 1 w 2 : maintenance fi zouz intervalles mtab3in ("1100" = intervalle 1 w 2)
# el ba9i : maintenance fi intervalle wa7ed
options_maintenance = [
    ["1100", "0110", "0011"],
    ["1100", "0110", "0011"],
    ["1000", "0100", "0010", "0001"],
    ["1000", "0100", "0010", "0001"],
    ["1000", "0100", "0010", "0001"],
    ["1000", "0100", "0010", "0001"],
    ["1000", "0100", "0010", "0001"],
]


def reserves_nettes(solution):
    # solution[unite] = numero el option eli 5tarneha l unite hedhi
    # reserve = capacite totale - capacite eli fel maintenance - demande
    liste_reserves = []
    for intervalle in range(nombre_intervalles):
        capacite_en_maintenance = 0
        for unite in range(nombre_unites):
            if options_maintenance[unite][solution[unite]][intervalle] == "1":
                capacite_en_maintenance += capacites[unite]
        liste_reserves.append(capacite_totale - capacite_en_maintenance - demandes[intervalle])
    return liste_reserves


def performance(solution):
    # n7ebou akber reserve minimale ; ken negative (demande ma tetghattach) n7otou 0
    return max(0, min(reserves_nettes(solution)))


def affichage(solution):
    chromosome = " ".join(options_maintenance[unite][solution[unite]] for unite in range(nombre_unites))
    print("chromosome :", chromosome)
    print("reserves par intervalle :", reserves_nettes(solution))
    print("performance (reserve minimale) :", performance(solution))


def selection_roulette(population, liste_fitness):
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


taille_population = 40
nombre_generations = 100
probabilite_croisement = 0.8
probabilite_mutation = 0.1

# population initiale : kol unite tekhou option aleatoire
population = []
for individu in range(taille_population):
    population.append([random.randint(0, len(options_maintenance[unite]) - 1) for unite in range(nombre_unites)])

for generation in range(nombre_generations):
    # n7asbou el fitness mara wa7da bark l generation lkol
    population.sort(key=lambda individu: -performance(individu))   # men a7sen l a5yeb
    liste_fitness = [performance(individu) for individu in population]

    # elitisme : el zouz a7sen individus ya3dou direct lel generation jaya
    nouvelle_population = [population[0][:], population[1][:]]

    while len(nouvelle_population) < taille_population:
        # selection b roulette
        parent1 = selection_roulette(population, liste_fitness)
        parent2 = selection_roulette(population, liste_fitness)

        # croisement a un point
        if random.random() < probabilite_croisement:
            point_coupure = random.randint(1, nombre_unites - 1)
            enfant1 = parent1[:point_coupure] + parent2[point_coupure:]
            enfant2 = parent2[:point_coupure] + parent1[point_coupure:]
        else:
            enfant1 = parent1[:]
            enfant2 = parent2[:]

        # mutation : nbadlou el option mta3 unite
        for enfant in (enfant1, enfant2):
            for unite in range(nombre_unites):
                if random.random() < probabilite_mutation:
                    enfant[unite] = random.randint(0, len(options_maintenance[unite]) - 1)

        nouvelle_population.append(enfant1)
        if len(nouvelle_population) < taille_population:
            nouvelle_population.append(enfant2)
    population = nouvelle_population

    if generation % 10 == 0:
        print("generation", generation, "-> meilleure reserve :", performance(max(population, key=performance)))

print()
affichage(max(population, key=performance))
