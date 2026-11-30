# voyageur de commerce (tsp) - pso (essaim de particules)
# el particule fiha nombres reels, n9arrtbou el villes 7asb hal nombres bech yetla3 el chemin
import random
import math

nombre_villes = int(input("donner le nombre de villes : "))

villes = []
for ville in range(nombre_villes):
    villes.append((random.randint(0, 100), random.randint(0, 100)))


def distance(ville_depart, ville_arrivee):
    difference_x = villes[ville_depart][0] - villes[ville_arrivee][0]
    difference_y = villes[ville_depart][1] - villes[ville_arrivee][1]
    return math.sqrt(difference_x ** 2 + difference_y ** 2)


def decodage(position):
    # n7awlou el position (reels) l chemin : el ville eli 3andha a9al valeur temchi lowla
    return sorted(range(nombre_villes), key=lambda ville: position[ville])


def longueur_chemin(position):
    chemin = decodage(position)
    longueur_totale = 0
    for indice in range(nombre_villes):
        longueur_totale += distance(chemin[indice], chemin[(indice + 1) % nombre_villes])
    return longueur_totale


nombre_particules = 30
nombre_iterations = 200
inertie = 0.7
coefficient_personnel = 1.5
coefficient_social = 1.5

# initialisation : positions aleatoires w vitesses b 0
positions = []
vitesses = []
for particule in range(nombre_particules):
    positions.append([random.random() for ville in range(nombre_villes)])
    vitesses.append([0.0] * nombre_villes)

meilleures_positions_personnelles = [position[:] for position in positions]
meilleure_position_globale = min(positions, key=longueur_chemin)[:]

for iteration in range(nombre_iterations):
    for particule in range(nombre_particules):
        for dimension in range(nombre_villes):
            hasard1 = random.random()
            hasard2 = random.random()
            # mise a jour mta3 el vitesse : inertie + partie personnelle + partie sociale
            vitesses[particule][dimension] = (inertie * vitesses[particule][dimension]
                + coefficient_personnel * hasard1 * (meilleures_positions_personnelles[particule][dimension] - positions[particule][dimension])
                + coefficient_social * hasard2 * (meilleure_position_globale[dimension] - positions[particule][dimension]))
            # mise a jour mta3 el position
            positions[particule][dimension] += vitesses[particule][dimension]

        # nchoufou ken l9ina a7sen men pbest w gbest
        if longueur_chemin(positions[particule]) < longueur_chemin(meilleures_positions_personnelles[particule]):
            meilleures_positions_personnelles[particule] = positions[particule][:]
            if longueur_chemin(positions[particule]) < longueur_chemin(meilleure_position_globale):
                meilleure_position_globale = positions[particule][:]

print("meilleur chemin :", decodage(meilleure_position_globale))
print("longueur :", round(longueur_chemin(meilleure_position_globale), 2))
