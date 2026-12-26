import pandas as pd

df = pd.read_csv("data/events.csv")

print("Avant nettoyage :", len(df))

df = df.drop_duplicates()

print("Après nettoyage :", len(df))

df.to_csv("data/events_clean.csv", index=False)