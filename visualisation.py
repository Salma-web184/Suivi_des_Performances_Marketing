import os
import pandas as pd
import matplotlib.pyplot as plt

os.makedirs("reports", exist_ok=True)

events_clean = pd.read_csv("data/events_clean.csv")
metrics = pd.read_csv("data/metrics.csv")

visiteurs = int((events_clean["evenement"] == "visite").sum())
inscrits = int((events_clean["evenement"] == "inscription").sum())
acheteurs = int((events_clean["evenement"] == "achat").sum())

plt.figure(figsize=(7, 5))
etapes = ["Visites", "Inscriptions", "Achats"]
valeurs = [visiteurs, inscrits, acheteurs]
couleurs = ["#4C78A8", "#72B7B2", "#54A24B"]
plt.bar(etapes, valeurs, color=couleurs)
plt.title("Entonnoir de conversion")
plt.ylabel("Nombre d'utilisateurs / evenements")
for i, v in enumerate(valeurs):
    plt.text(i, v + 1, str(v), ha="center")
plt.tight_layout()
plt.savefig("reports/entonnoir_conversion.png")
plt.close()

canaux = metrics["canal"]
first_touch = metrics["first_touch"]
last_touch = metrics["last_touch"]
x = range(len(canaux))
largeur = 0.35

plt.figure(figsize=(8, 5))
plt.bar([i - largeur / 2 for i in x], first_touch, width=largeur, label="First Touch", color="#4C78A8")
plt.bar([i + largeur / 2 for i in x], last_touch, width=largeur, label="Last Touch", color="#F58518")
plt.xticks(list(x), canaux)
plt.title("Comparaison Attribution : First Touch vs Last Touch")
plt.ylabel("Nombre d'achats attribues")
plt.legend()
plt.tight_layout()
plt.savefig("reports/attribution_first_vs_last.png")
plt.close()

cpa_first = metrics["cpa_first_touch"].fillna(0)
cpa_last = metrics["cpa_last_touch"].fillna(0)

plt.figure(figsize=(8, 5))
plt.bar([i - largeur / 2 for i in x], cpa_first, width=largeur, label="CPA First Touch", color="#4C78A8")
plt.bar([i + largeur / 2 for i in x], cpa_last, width=largeur, label="CPA Last Touch", color="#E45756")
plt.xticks(list(x), canaux)
plt.title("Comparaison du CPA par canal (DH)")
plt.ylabel("Cout par acquisition (DH)")
plt.legend()
plt.tight_layout()
plt.savefig("reports/cpa_par_canal.png")
plt.close()

print("Graphiques generes dans le dossier reports/")