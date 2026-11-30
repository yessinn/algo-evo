# ordonnancement (cedule) - aco (colonie de fourmis)
# planification mta3 maintenance mta3 7 unites electriques 3la 4 intervalles
# kol fourmi t5tar option maintenance l kol unite, wa7da ba3d o5ra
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


def reserve_partielle(solution_partielle):
    # nafs el 7seb ama ken bel unites eli 5tarnelhom option deja
    liste_reserves = []
    for intervalle in range(nombre_intervalles):
        capacite_en_maintenance = 0
        for unite in range(len(solution_partielle)):
            if options_maintenance[unite][solution_partielle[unite]][intervalle] == "1":
                capacite_en_maintenance += capacites[unite]
        liste_reserves.append(capacite_totale - capacite_en_maintenance - demandes[intervalle])
    return min(liste_reserves)


nombre_fourmis = 20
nombre_iterations = 50
alpha = 1
beta = 2
taux_evaporation = 0.5

# pheromone[unite][option] : 9adeh el option hedhi behia l unite hedhi
pheromone = [[1.0] * len(options_maintenance[unite]) for unite in range(nombre_unites)]

meilleure_solution = []
meilleure_performance = -1

for iteration in range(nombre_iterations):
    solutions_fourmis = []

    for fourmi in range(nombre_fourmis):
        solution = []
        for unite in range(nombre_unites):
            options_possibles = list(range(len(options_maintenance[unite])))
            probabilites = []
            for option in options_possibles:
                # visibilite : el option eli t5alli reserve akbar a7sen (minimum 1 bech ma ykounech 0)
                visibilite = max(1, reserve_partielle(solution + [option]))
                probabilites.append(pheromone[unite][option] ** alpha * visibilite ** beta)
            option_choisie = random.choices(options_possibles, weights=probabilites)[0]
            solution.append(option_choisie)

        solutions_fourmis.append(solution)
        if performance(solution) > meilleure_performance:
            meilleure_solution = solution
            meilleure_performance = performance(solution)

    # evaporation
    for unite in range(nombre_unites):
        for option in range(len(options_maintenance[unite])):
            pheromone[unite][option] *= (1 - taux_evaporation)

    # depot : kol ma el reserve akbar, kol ma el pheromone akthar
    for solution in solutions_fourmis:
        for unite in range(nombre_unites):
            pheromone[unite][solution[unite]] += performance(solution) / 100

    if iteration % 10 == 0:
        print("iteration", iteration, "-> meilleure reserve :", meilleure_performance)

print()
affichage(meilleure_solution)
