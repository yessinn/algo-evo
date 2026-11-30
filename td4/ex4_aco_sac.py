# td4 exercice 4 : sac a dos avec colonie de fourmis
# distance bin zouz objets : d(i, j) = |v_i / p_i - v_j / p_j| + 1
import random

valeurs = [24, 20, 30, 40, 12]
poids = [8, 5, 2, 7, 4]
capacite = 15
nombre_objets = len(poids)

nombre_fourmis = nombre_objets      # fourmi l kol objet de depart
nombre_iterations = 100
alpha = 2
beta = 2
taux_evaporation = 0.5


def distance(objet1, objet2):
    return abs(valeurs[objet1] / poids[objet1] - valeurs[objet2] / poids[objet2]) + 1


def valeur_totale(solution):
    return sum(valeurs[objet] * solution[objet] for objet in range(nombre_objets))


# pheromone 3la el arete (objet1, objet2), fel bidaya tau0 = 2
pheromone = [[2.0] * nombre_objets for objet in range(nombre_objets)]

meilleure_solution = [0] * nombre_objets
meilleure_valeur = 0

for iteration in range(nombre_iterations):
    solutions_fourmis = []

    for fourmi in range(nombre_fourmis):
        # kol fourmi tebda b objet (el fourmi numero k tebda bel objet k)
        solution = [0] * nombre_objets
        dernier_objet = fourmi
        solution[dernier_objet] = 1
        place_restante = capacite - poids[dernier_objet]
        chemin = [dernier_objet]

        objets_possibles = [objet for objet in range(nombre_objets) if solution[objet] == 0 and poids[objet] <= place_restante]
        while len(objets_possibles) > 0:
            # proba = pheromone^alpha * (1/distance)^beta
            probabilites = [pheromone[dernier_objet][objet] ** alpha * (1 / distance(dernier_objet, objet)) ** beta
                            for objet in objets_possibles]
            objet_choisi = random.choices(objets_possibles, weights=probabilites)[0]
            solution[objet_choisi] = 1
            place_restante -= poids[objet_choisi]
            chemin.append(objet_choisi)
            dernier_objet = objet_choisi
            objets_possibles = [objet for objet in range(nombre_objets) if solution[objet] == 0 and poids[objet] <= place_restante]

        if place_restante < 0:
            # el objet de depart wa7dou akber mel sac -> solution mouch valable
            continue
        solutions_fourmis.append((chemin, valeur_totale(solution)))
        if valeur_totale(solution) > meilleure_valeur:
            meilleure_solution = solution
            meilleure_valeur = valeur_totale(solution)

    # evaporation
    for objet1 in range(nombre_objets):
        for objet2 in range(nombre_objets):
            pheromone[objet1][objet2] *= (1 - taux_evaporation)

    # depot 3la el aretes mta3 kol fourmi
    for chemin, valeur in solutions_fourmis:
        for position in range(len(chemin) - 1):
            pheromone[chemin[position]][chemin[position + 1]] += valeur / 100

print("objets pris :", meilleure_solution)
print("valeur :", meilleure_valeur, "| poids :", sum(poids[objet] * meilleure_solution[objet] for objet in range(nombre_objets)))
