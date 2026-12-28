import pandas as pd

couts = pd.read_csv("data/costs.csv")

attribution = pd.read_csv("data/comparaison_canaux.csv")

df = pd.merge(couts, attribution, on="canal")

print(df)
def calcul_cpa(cout, acquisitions):
    if acquisitions == 0:
        return None

    return round(cout / acquisitions, 2)


df["cpa_first_touch"] = df.apply(
    lambda ligne: calcul_cpa(ligne["cout"], ligne["first_touch"]),
    axis=1
)

df["cpa_last_touch"] = df.apply(
    lambda ligne: calcul_cpa(ligne["cout"], ligne["last_touch"]),
    axis=1
)

print(df)

df.to_csv("data/metrics.csv", index=False)