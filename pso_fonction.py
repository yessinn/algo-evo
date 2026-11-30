# pso - minimum mta3 el fonction de rastrigin b zouz variables x w y
# f(x, y) = x^2 - 10*cos(2*pi*x) + y^2 - 10*cos(2*pi*y) + 20
# el minimum el exact : x = 0, y = 0, f = 0
import random
import math


def fonction_objectif(x, y):
    return x ** 2 - 10 * math.cos(2 * math.pi * x) + y ** 2 - 10 * math.cos(2 * math.pi * y) + 20


def limiter(valeur, minimum, maximum):
    # nraj3ou el valeur bin el minimum w el maximum (kima np.clip)
    return max(minimum, min(maximum, valeur))


# parametres mta3 el pso (kima fel cours)
nombre_particules = 50
nombre_iterations = 100
inertie_minimale = 0.4
inertie_maximale = 0.9
coefficient_personnel = random.uniform(0, 3)
coefficient_social = random.uniform(0, 3)
position_minimale = -5.12
position_maximale = 5.12
vitesse_minimale = -1.0
vitesse_maximale = 1.0

# initialisation : positions w vitesses aleatoires fel bornes
x = [random.uniform(position_minimale, position_maximale) for particule in range(nombre_particules)]
y = [random.uniform(position_minimale, position_maximale) for particule in range(nombre_particules)]
vitesse_x = [random.uniform(vitesse_minimale, vitesse_maximale) for particule in range(nombre_particules)]
vitesse_y = [random.uniform(vitesse_minimale, vitesse_maximale) for particule in range(nombre_particules)]

# pbest fel bidaya = el position mta3 kol particule
pbest_x = x[:]
pbest_y = y[:]
pbest_valeur = [fonction_objectif(x[particule], y[particule]) for particule in range(nombre_particules)]

# gbest = el particule eli 3andha a9al valeur (5atr n7ebou el minimum)
meilleure_particule = pbest_valeur.index(min(pbest_valeur))
gbest_x = pbest_x[meilleure_particule]
gbest_y = pbest_y[meilleure_particule]

for iteration in range(nombre_iterations):
    # el inertie tetbaddel m3a kol iteration (kima fel cours)
    inertie = inertie_minimale + (inertie_maximale - inertie_minimale) * (iteration / nombre_iterations)

    for particule in range(nombre_particules):
        hasard1 = random.random()
        hasard2 = random.random()

        # mise a jour mta3 el vitesse 3al x w 3al y
        nouvelle_vitesse_x = (inertie * vitesse_x[particule]
                              + coefficient_personnel * hasard1 * (pbest_x[particule] - x[particule])
                              + coefficient_social * hasard2 * (gbest_x - x[particule]))
        nouvelle_vitesse_y = (inertie * vitesse_y[particule]
                              + coefficient_personnel * hasard1 * (pbest_y[particule] - y[particule])
                              + coefficient_social * hasard2 * (gbest_y - y[particule]))

        # el vitesse ma tfoutch el bornes
        vitesse_x[particule] = limiter(nouvelle_vitesse_x, vitesse_minimale, vitesse_maximale)
        vitesse_y[particule] = limiter(nouvelle_vitesse_y, vitesse_minimale, vitesse_maximale)

        # mise a jour mta3 el position, w ma to5rejch mel bornes
        x[particule] = limiter(x[particule] + vitesse_x[particule], position_minimale, position_maximale)
        y[particule] = limiter(y[particule] + vitesse_y[particule], position_minimale, position_maximale)

        # ken l9ina valeur a9al -> nbadlou el pbest
        valeur_actuelle = fonction_objectif(x[particule], y[particule])
        if valeur_actuelle < pbest_valeur[particule]:
            pbest_x[particule] = x[particule]
            pbest_y[particule] = y[particule]
            pbest_valeur[particule] = valeur_actuelle

    # mise a jour mta3 el gbest
    meilleure_particule = pbest_valeur.index(min(pbest_valeur))
    gbest_x = pbest_x[meilleure_particule]
    gbest_y = pbest_y[meilleure_particule]

    if iteration % 10 == 0:
        print("iteration", iteration, "-> meilleure valeur :", round(fonction_objectif(gbest_x, gbest_y), 4))

print()
print("meilleure solution trouvee : x =", round(gbest_x, 4), "| y =", round(gbest_y, 4))
print("meilleure valeur trouvee :", round(fonction_objectif(gbest_x, gbest_y), 4))
