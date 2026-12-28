import pandas as pd

df = pd.read_csv("data/events_clean.csv")
parcours = pd.read_csv("data/parcours.csv")

df["timestamp"] = pd.to_datetime(df["timestamp"])

# Garder uniquement les parcours complets
complets = parcours[parcours["statut"] == "complet"]

df = df[df["user_id"].isin(complets["user_id"])]

df = df.sort_values(["user_id", "timestamp"])

resultats = []

for user_id, groupe in df.groupby("user_id"):

    first_touch = groupe["canal"].iloc[0]

    last_touch = groupe["canal"].iloc[-1]

    resultats.append({
        "user_id": user_id,
        "first_touch": first_touch,
        "last_touch": last_touch
    })

df_attribution = pd.DataFrame(resultats)

print(df_attribution)
first = df_attribution["first_touch"].value_counts()

last = df_attribution["last_touch"].value_counts()

comparaison = pd.DataFrame({
    "first_touch": first,
    "last_touch": last
})

comparaison = comparaison.reindex(
    ["Facebook", "Instagram", "Google Ads", "Email"]
).fillna(0).astype(int)

comparaison["ecart"] = (
    comparaison["last_touch"] - comparaison["first_touch"]
)

print(comparaison)
df_attribution.to_csv("data/attribution.csv", index=False)

comparaison.to_csv(
    "data/comparaison_canaux.csv",
    index_label="canal"
)

print("Total First Touch :", comparaison["first_touch"].sum())
print("Total Last Touch :", comparaison["last_touch"].sum())