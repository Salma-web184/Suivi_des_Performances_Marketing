import pandas as pd

df = pd.read_csv("data/events.csv")
nb_avant = len(df)

df = df.drop_duplicates()
nb_apres = len(df)

print("Avant nettoyage :", nb_avant)
print("Doublons supprimés :", nb_avant - nb_apres)
print("Après nettoyage :", nb_apres)

df.to_csv("data/events_clean.csv", index=False)
