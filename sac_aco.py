# sac a dos - aco (colonie de fourmis)
# kol fourmi t7ot objets wa7ed wa7ed fel sac ma dam fama blasa
import random

poids = [12, 2, 1, 1, 4, 7, 3, 5]
valeurs = [4, 2, 1, 2, 10, 8, 5, 6]
capacite = 15
nombre_objets = len(poids)

nombre_fourmis = 10
nombre_iterations = 50
alpha = 1
beta = 2
taux_evaporation = 0.5

# pheromone 3la kol objet, w el visibilite = valeur / poids (objet rentable a7sen)
pheromone = [1.0] * nombre_objets
visibilite = [valeurs[objet] / poids[objet] for objet in range(nombre_objets)]

meilleure_solution = []
meilleure_valeur = 0

for iteration in range(nombre_iterations):
    solutions_fourmis = []

    for fourmi in range(nombre_fourmis):
        solution = [0] * nombre_objets
        place_restante = capacite
        # el objets eli mazelou barra w ydo5lou fel sac
        objets_possibles = [objet for objet in range(nombre_objets) if poids[objet] <= place_restante]
        while len(objets_possibles) > 0:
            probabilites = [pheromone[objet] ** alpha * visibilite[objet] ** beta for objet in objets_possibles]
            objet_choisi = random.choices(objets_possibles, weights=probabilites)[0]
            solution[objet_choisi] = 1
            place_restante -= poids[objet_choisi]
            objets_possibles = [objet for objet in range(nombre_objets)
                                if solution[objet] == 0 and poids[objet] <= place_restante]

        valeur = sum(valeurs[objet] * solution[objet] for objet in range(nombre_objets))
        solutions_fourmis.append((solution, valeur))
        if valeur > meilleure_valeur:
            meilleure_solution = solution
            meilleure_valeur = valeur

    # evaporation
    for objet in range(nombre_objets):
        pheromone[objet] *= (1 - taux_evaporation)

    # depot : kol ma el valeur akbar, kol ma el pheromone akthar
    for solution, valeur in solutions_fourmis:
        for objet in range(nombre_objets):
            if solution[objet] == 1:
                pheromone[objet] += valeur / 100

poids_final = sum(poids[objet] * meilleure_solution[objet] for objet in range(nombre_objets))
print("objets pris :", meilleure_solution)
print("valeur :", meilleure_valeur, "| poids :", poids_final)
