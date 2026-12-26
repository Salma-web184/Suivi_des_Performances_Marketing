import random
import pandas as pd
from datetime import datetime, timedelta

canaux = ["Facebook", "Instagram", "Google Ads", "Email"]

types_evenements = ["visite", "inscription", "achat"]

nombre_evenements = 200

evenements = []

def creer_evenement(user_id, type_evenement, date):
    return {
        "user_id": user_id,
        "canal": random.choice(canaux),
        "evenement": type_evenement,
        "timestamp": date
    }
date = datetime.now()

# Cas 1 : achat sans visite
evenements.append(
    creer_evenement("TEST001", "achat", date)
)

# Cas 2 : parcours multicanal
evenements.append({
    "user_id": "TEST002",
    "canal": "Facebook",
    "evenement": "visite",
    "timestamp": date
})

evenements.append({
    "user_id": "TEST002",
    "canal": "Instagram",
    "evenement": "inscription",
    "timestamp": date + timedelta(minutes=10)
})

evenements.append({
    "user_id": "TEST002",
    "canal": "Instagram",
    "evenement": "achat",
    "timestamp": date + timedelta(minutes=20)
})

# Cas 3 : doublon
evenements.append(evenements[-1].copy())
i = 1

while len(evenements) < nombre_evenements:

    user_id = f"U{i:03d}"
    date = datetime.now()

    evenements.append(creer_evenement(user_id, "visite", date))

    if random.random() < 0.6 and len(evenements) < nombre_evenements:

        date = date + timedelta(minutes=10)
        evenements.append(creer_evenement(user_id, "inscription", date))

        if random.random() < 0.5 and len(evenements) < nombre_evenements:

            date = date + timedelta(minutes=15)
            evenements.append(creer_evenement(user_id, "achat", date))

    i += 1

print("Nombre d'événements :", len(evenements))
print("Nombre d'utilisateurs :", len(set(e["user_id"] for e in evenements)))
df = pd.DataFrame(evenements)

print(df.head())

df.to_csv("data/events.csv", index=False)

print("Fichier CSV créé avec succès")