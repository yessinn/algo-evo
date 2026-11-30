# td4 exercice 3 : pso pour le maximum de f(x) = -x^2 + 4x, x dans [-5, 5]
# x = position, v = vitesse
import random

borne_minimale = -5
borne_maximale = 5
inertie = 0.8                  # c1
coefficient_personnel = 2      # c2
coefficient_social = 2         # c3


def f(x):
    return -x ** 2 + 4 * x


def limiter(x):
    return max(borne_minimale, min(borne_maximale, x))


def initialisation(nombre_particules):
    # question 2a : particules w vitesses aleatoires, w n7asbou pbest w gbest
    x = [random.uniform(borne_minimale, borne_maximale) for particule in range(nombre_particules)]
    v = [random.uniform(-1, 1) for particule in range(nombre_particules)]
    pbest = x[:]
    gbest = max(pbest, key=f)
    return x, v, pbest, gbest


def iteration_pso(x, v, pbest, gbest, hasard1=-1, hasard2=-1):
    # ken ma 3tinech r1 w r2 (-1), nekhdhouhom bel hasard
    for particule in range(len(x)):
        r1 = random.random() if hasard1 < 0 else hasard1
        r2 = random.random() if hasard2 < 0 else hasard2
        v[particule] = (inertie * v[particule]
                        + coefficient_personnel * r1 * (pbest[particule] - x[particule])
                        + coefficient_social * r2 * (gbest - x[particule]))
        x[particule] = limiter(x[particule] + v[particule])
        if f(x[particule]) > f(pbest[particule]):
            pbest[particule] = x[particule]
    gbest = max(pbest, key=f)
    return gbest


# ---- question 1 : x1 = 2, x2 = 4, x3 = -1, v = 0, r1 = r2 = 0.5 ----
x = [2, 4, -1]
v = [0, 0, 0]
pbest = x[:]
gbest = max(pbest, key=f)
print("question 1")
print("pbest :", pbest, "| f(pbest) :", [f(valeur) for valeur in pbest])
print("gbest :", gbest)
gbest = iteration_pso(x, v, pbest, gbest, 0.5, 0.5)
print("iteration 1 -> x :", x, "| v :", v, "| pbest :", pbest, "| gbest :", gbest)

# ---- question 2 : pso complet avec n particules ----
print()
print("question 2")
nombre_particules = int(input("nombre de particules : "))
x, v, pbest, gbest = initialisation(nombre_particules)
for iteration in range(50):
    gbest = iteration_pso(x, v, pbest, gbest)
print("resultat : x =", round(gbest, 4), "| f(x) =", round(f(gbest), 4))
