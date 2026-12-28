import pandas as pd

df = pd.read_csv("data/events_clean.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])

df = df.sort_values(["user_id", "timestamp"])

parcours = df.groupby("user_id")

resultats = []

for user_id, groupe in parcours:

    etapes = groupe["evenement"].tolist()

    if etapes == ["visite", "inscription", "achat"]:
        statut = "complet"

    elif etapes == ["visite"] or etapes == ["visite", "inscription"]:
        statut = "incomplet"

    else:
        statut = "anormal"

    resultats.append({
        "user_id": user_id,
        "parcours": " -> ".join(etapes),
        "statut": statut
    })

df_parcours = pd.DataFrame(resultats)

print(df_parcours["statut"].value_counts())

df_parcours.to_csv("data/parcours.csv", index=False)