# voyageur de commerce (tsp) - algorithme genetique
import random
import math

nombre_villes = int(input("donner le nombre de villes : "))

# n7otou les villes b coordonnees aleatoires bin 0 w 100
villes = []
for ville in range(nombre_villes):
    villes.append((random.randint(0, 100), random.randint(0, 100)))


def distance(ville_depart, ville_arrivee):
    # distance euclidienne 3adia bin zouz villes
    difference_x = villes[ville_depart][0] - villes[ville_arrivee][0]
    difference_y = villes[ville_depart][1] - villes[ville_arrivee][1]
    return math.sqrt(difference_x ** 2 + difference_y ** 2)


def longueur_chemin(chemin):
    # n7asbou toul el tour lkol, w nraj3ou lel ville lowla (3la 5atr % nombre_villes)
    longueur_totale = 0
    for position in range(nombre_villes):
        longueur_totale += distance(chemin[position], chemin[(position + 1) % nombre_villes])
    return longueur_totale


def fitness(chemin):
    # kol ma el chemin a9sar, kol ma el fitness akber
    return 1 / longueur_chemin(chemin)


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


taille_population = 50
nombre_generations = 200
probabilite_mutation = 0.1

# population initiale : kol individu howa permutation mta3 el villes
population = []
for individu in range(taille_population):
    population.append(random.sample(range(nombre_villes), nombre_villes))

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

        # croisement : nekhou bidayet parent1, w nkamlou bel villes eli mazelou bel ordre mta3 parent2
        point_coupure = random.randint(1, nombre_villes - 1)
        enfant = parent1[:point_coupure]
        for ville in parent2:
            if ville not in enfant:
                enfant.append(ville)

        # mutation : nbadlou blayes zouz villes
        if random.random() < probabilite_mutation:
            position1, position2 = random.sample(range(nombre_villes), 2)
            enfant[position1], enfant[position2] = enfant[position2], enfant[position1]

        nouvelle_population.append(enfant)
    population = nouvelle_population

meilleur_chemin = max(population, key=fitness)
print("meilleur chemin :", meilleur_chemin)
print("longueur :", round(longueur_chemin(meilleur_chemin), 2))
