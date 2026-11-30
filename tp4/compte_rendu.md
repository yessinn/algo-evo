# compte rendu tp4

hriz yessine - lsi3

## exercice 1

formule : m(H,t+1) = m(H,t) * f(H)/f_moy * (1 - pc*d(H)/(l-1) - o(H)*pm)

f_moy = 50/4 = 12.5

a) H1 = 1**** -> chaines 1 et 2, f(H1) = 15, d = 0, o = 1
m = 2 * 15/12.5 * (1 - 0 - 0.01) = **2.376**

b) H2 = 0**10 -> chaine 4, f(H2) = 15, d = 4, o = 3
m = 1 * 15/12.5 * (1 - 0.1*4/4 - 0.03) = **1.044**

## exercice 2

f_moy = 80/4 = 20

1) H1 = 1*0**1 : chaines 1 et 2
H2 = 0**0** : chaines 3 et 4

2) d(H1) = 5 , d(H2) = 3

3) entre 2^6 = 64 et 4 * 2^6 = 256

4) f(H1) = 25 , o = 3
m = 2 * 25/20 * (1 - 0.6*5/5 - 0.03) = **0.925**

5) f(H2) = 15 , o = 2
m = 2 * 15/20 * (1 - 0.6*3/5 - 0.02) = **0.93**

6) sans croisement et mutation : m(H2,t) = 2 * (15/20)^t = 2 * 0.75^t
t=1 : 1.5 / t=2 : 1.125 / t=3 : 0.84 < 1
donc H2 disparait a la **generation 3**

## exercice 3

code : `ex3_pso.py`

1) f(2) = 4 , f(4) = 0 , f(-1) = -5

a) pbest1 = 2 , pbest2 = 4 , pbest3 = -1

b) gbest = 2

c) on prend r1 = r2 = 0.5
v = 0.8*v + 2*r1*(pbest - x) + 2*r2*(gbest - x)

- particule 1 : v = 0 , x = 2
- particule 2 : v = 2*0.5*(2-4) = -2 , x = 2
- particule 3 : v = 2*0.5*(2+1) = 3 , x = 2

pbest = 2, 2, 2 et gbest = 2 (f = 4)

2) a) voir fonction `initialisation` dans le code

b) complexite O(n)

c) voir le code, complexite O(n * nombre iterations)

## exercice 4

code : `ex4_aco_sac.py`

1) solution = (x1, ..., xn) avec xi = 1 si on prend l'objet i sinon 0
nombre de solutions = 2^n

2) max somme(Vi * xi)
avec somme(pi * xi) <= C et xi dans {0, 1}

3) n fourmis, chaque fourmi commence par un objet et ajoute des objets avec la proba tau^alpha * eta^beta tant que le sac n'est pas plein, apres elle depose la pheromone

4) d(i, j) = |Vi/pi - Vj/pj| + 1

5) voir le code. resultat avec les donnees de l'exemple (C = 15) : valeur 90 (objets 2, 3, 4)
