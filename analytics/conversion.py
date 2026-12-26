import pandas as pd

df = pd.read_csv("data/events_clean.csv")
parcours = pd.read_csv("data/parcours.csv")

# Exclure les parcours anormaux
valides = parcours[parcours["statut"] != "anormal"]

df = df[df["user_id"].isin(valides["user_id"])]

# Compter les utilisateurs uniques
visiteurs = df[df["evenement"] == "visite"]["user_id"].nunique()

inscrits = df[df["evenement"] == "inscription"]["user_id"].nunique()

acheteurs = df[df["evenement"] == "achat"]["user_id"].nunique()

print("Visiteurs :", visiteurs)
print("Inscrits :", inscrits)
print("Acheteurs :", acheteurs)
def taux_conversion(numerateur, denominateur):
    if denominateur == 0:
        return None

    return round(numerateur / denominateur * 100, 2)


taux_vi = taux_conversion(inscrits, visiteurs)

taux_ia = taux_conversion(acheteurs, inscrits)

taux_global = taux_conversion(acheteurs, visiteurs)

print("Visite -> Inscription :", taux_vi, "%")
print("Inscription -> Achat :", taux_ia, "%")
print("Conversion globale :", taux_global, "%")
resultats = [
    {
        "indicateur": "visite_inscription",
        "numerateur": inscrits,
        "denominateur": visiteurs,
        "taux": taux_vi
    },
    {
        "indicateur": "inscription_achat",
        "numerateur": acheteurs,
        "denominateur": inscrits,
        "taux": taux_ia
    },
    {
        "indicateur": "conversion_globale",
        "numerateur": acheteurs,
        "denominateur": visiteurs,
        "taux": taux_global
    }
]

df_conversion = pd.DataFrame(resultats)

df_conversion.to_csv("data/conversions.csv", index=False)