# ordonnancement (cedule) - pso (essaim de particules)
# planification mta3 maintenance mta3 7 unites electriques 3la 4 intervalles
# el position reelle, el option = partie entiere mta3ha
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


def decodage(position):
    # n7awlou kol reel l numero option (w ma n5alluhch yo5rej mel intervalle)
    solution = []
    for unite in range(nombre_unites):
        option = int(abs(position[unite]))
        solution.append(min(option, len(options_maintenance[unite]) - 1))
    return solution


def fitness(position):
    return performance(decodage(position))


nombre_particules = 30
nombre_iterations = 100
inertie = 0.7
coefficient_personnel = 1.5
coefficient_social = 1.5

positions = []
vitesses = []
for particule in range(nombre_particules):
    positions.append([random.uniform(0, len(options_maintenance[unite])) for unite in range(nombre_unites)])
    vitesses.append([0.0] * nombre_unites)

meilleures_positions_personnelles = [position[:] for position in positions]
meilleure_position_globale = max(positions, key=fitness)[:]

for iteration in range(nombre_iterations):
    for particule in range(nombre_particules):
        for unite in range(nombre_unites):
            hasard1 = random.random()
            hasard2 = random.random()
            # vitesse = inertie + partie personnelle + partie sociale
            vitesses[particule][unite] = (inertie * vitesses[particule][unite]
                + coefficient_personnel * hasard1 * (meilleures_positions_personnelles[particule][unite] - positions[particule][unite])
                + coefficient_social * hasard2 * (meilleure_position_globale[unite] - positions[particule][unite]))
            positions[particule][unite] += vitesses[particule][unite]

        # houni n7ebou akber reserve, donc ">"
        if fitness(positions[particule]) > fitness(meilleures_positions_personnelles[particule]):
            meilleures_positions_personnelles[particule] = positions[particule][:]
            if fitness(positions[particule]) > fitness(meilleure_position_globale):
                meilleure_position_globale = positions[particule][:]

    if iteration % 10 == 0:
        print("iteration", iteration, "-> meilleure reserve :", fitness(meilleure_position_globale))

print()
affichage(decodage(meilleure_position_globale))
