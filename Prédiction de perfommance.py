import math


U0 = float(input("Charge initiale (km/semaine) : "))
U_max = float(input("Charge maximale supportable (km/semaine) : "))

T0_min = float(input("Temps actuel au 5 km (en minutes) : "))
T0 = T0_min * 60  # conversion en secondes

semaines = int(input("Nombre de semaines de simulation : "))


k = 1
p = k / U0
p = min(max(p, 0.01), 0.08)  # borne entre 1% et 8%


c = 120
a = c / T0


U = []
T = []

U.append(U0)
T.append(T0)


for n in range(semaines):
    # Suite pour la charge (convergence vers U_max)
    U_next = U[n] + p * (U_max - U[n])

    # Suite pour la performance (temps diminue)
    T_next = T[n] - a * math.log(1 + U[n])

    U.append(U_next)
    T.append(T_next)<


print("\nÉvolution de l'entraînement et des performances :\n")

for i in range(len(U)):
    minutes = int(T[i] // 60)
    secondes = int(T[i] % 60)

    print(f"Semaine {i} : Charge = {U[i]:.2f} km | Temps 5 km = {minutes} min {secondes} s")


print("\nParamètres calculés automatiquement :")
print(f"Progression hebdomadaire : {p * 100:.2f} %")
print(f"Coefficient d'adaptation : {a:.4f}")