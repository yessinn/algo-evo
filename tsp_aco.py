# voyageur de commerce (tsp) - aco (colonie de fourmis)
import random
import math

nombre_villes = int(input("donner le nombre de villes : "))

villes = []
for ville in range(nombre_villes):
    villes.append((random.randint(0, 100), random.randint(0, 100)))


def distance(ville_depart, ville_arrivee):
    difference_x = villes[ville_depart][0] - villes[ville_arrivee][0]
    difference_y = villes[ville_depart][1] - villes[ville_arrivee][1]
    # nzidou 0.0001 bech ma n9asmouch 3la 0 ken zouz villes fi nafs el blasa
    return math.sqrt(difference_x ** 2 + difference_y ** 2) + 0.0001


def longueur_chemin(chemin):
    longueur_totale = 0
    for indice in range(nombre_villes):
        longueur_totale += distance(chemin[indice], chemin[(indice + 1) % nombre_villes])
    return longueur_totale


nombre_fourmis = 20
nombre_iterations = 100
alpha = 1                 # importance mta3 el pheromone
beta = 2                  # importance mta3 el visibilite (1/distance)
taux_evaporation = 0.5
quantite_pheromone = 100

# pheromone fel bidaya kifkif 3la el aretes lkol
pheromone = [[1.0] * nombre_villes for ville in range(nombre_villes)]

meilleur_chemin = []
meilleure_longueur = float("inf")

for iteration in range(nombre_iterations):
    chemins_fourmis = []

    for fourmi in range(nombre_fourmis):
        # kol fourmi tebda men ville aleatoire
        chemin = [random.randint(0, nombre_villes - 1)]
        while len(chemin) < nombre_villes:
            ville_actuelle = chemin[-1]
            villes_possibles = [ville for ville in range(nombre_villes) if ville not in chemin]
            # proba (actuelle -> suivante) proportionnelle l pheromone^alpha * (1/distance)^beta
            poids = []
            for ville in villes_possibles:
                poids.append(pheromone[ville_actuelle][ville] ** alpha * (1 / distance(ville_actuelle, ville)) ** beta)
            ville_suivante = random.choices(villes_possibles, weights=poids)[0]
            chemin.append(ville_suivante)

        chemins_fourmis.append(chemin)
        if longueur_chemin(chemin) < meilleure_longueur:
            meilleur_chemin = chemin
            meilleure_longueur = longueur_chemin(chemin)

    # evaporation : el pheromone tna9es
    for ville_depart in range(nombre_villes):
        for ville_arrivee in range(nombre_villes):
            pheromone[ville_depart][ville_arrivee] *= (1 - taux_evaporation)

    # depot : kol fourmi t7ot quantite / longueur 3la el aretes mta3ha
    for chemin in chemins_fourmis:
        depot = quantite_pheromone / longueur_chemin(chemin)
        for indice in range(nombre_villes):
            ville_depart = chemin[indice]
            ville_arrivee = chemin[(indice + 1) % nombre_villes]
            pheromone[ville_depart][ville_arrivee] += depot
            pheromone[ville_arrivee][ville_depart] += depot

print("meilleur chemin :", meilleur_chemin)
print("longueur :", round(meilleure_longueur, 2))
