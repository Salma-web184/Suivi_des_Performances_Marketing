import os
import pandas as pd

os.makedirs("reports", exist_ok=True)

events_clean = pd.read_csv("data/events_clean.csv")
parcours = pd.read_csv("data/parcours.csv")
conversions = pd.read_csv("data/conversions.csv")
attribution = pd.read_csv("data/attribution.csv")
comparaison = pd.read_csv("data/comparaison_canaux.csv")
metrics = pd.read_csv("data/metrics.csv")

visiteurs = int((events_clean["evenement"] == "visite").sum())
inscrits = int((events_clean["evenement"] == "inscription").sum())
acheteurs = int((events_clean["evenement"] == "achat").sum())

lignes_calculs = [
    {
        "Indicateur": "Conversion Visite -> Inscription",
        "Numerateur": inscrits,
        "Denominateur": visiteurs,
        "Formule": "(inscrits / visiteurs) * 100",
        "Resultat": f"{round((inscrits / visiteurs) * 100, 2)} %" if visiteurs > 0 else "Non calculable"
    },
    {
        "Indicateur": "Conversion Inscription -> Achat",
        "Numerateur": acheteurs,
        "Denominateur": inscrits,
        "Formule": "(acheteurs / inscrits) * 100",
        "Resultat": f"{round((acheteurs / inscrits) * 100, 2)} %" if inscrits > 0 else "Non calculable"
    },
    {
        "Indicateur": "Conversion globale Visite -> Achat",
        "Numerateur": acheteurs,
        "Denominateur": visiteurs,
        "Formule": "(acheteurs / visiteurs) * 100",
        "Resultat": f"{round((acheteurs / visiteurs) * 100, 2)} %" if visiteurs > 0 else "Non calculable"
    }
]

for _, row in metrics.iterrows():
    canal = row["canal"]
    cout = row["cout"]
    ft = row["first_touch"]
    lt = row["last_touch"]

    lignes_calculs.append({
        "Indicateur": f"CPA First Touch - {canal}",
        "Numerateur": cout,
        "Denominateur": ft,
        "Formule": "cout / achats_first_touch",
        "Resultat": f"{round(cout / ft, 2)} DH" if ft > 0 else "Non calculable"
    })
    lignes_calculs.append({
        "Indicateur": f"CPA Last Touch - {canal}",
        "Numerateur": cout,
        "Denominateur": lt,
        "Formule": "cout / achats_last_touch",
        "Resultat": f"{round(cout / lt, 2)} DH" if lt > 0 else "Non calculable"
    })

calculs_details = pd.DataFrame(lignes_calculs)
calculs_details.to_csv("reports/resultats.csv", index=False)

with pd.ExcelWriter("reports/rapport.xlsx", engine="openpyxl") as writer:
    calculs_details.to_excel(writer, sheet_name="Calculs_Detailles", index=False)
    metrics.to_excel(writer, sheet_name="CPA_Canaux", index=False)
    comparaison.to_excel(writer, sheet_name="Comparaison_Attribution", index=False)
    conversions.to_excel(writer, sheet_name="Conversions", index=False)
    attribution.to_excel(writer, sheet_name="Attribution_Users", index=False)
    parcours.to_excel(writer, sheet_name="Parcours", index=False)
    events_clean.to_excel(writer, sheet_name="Donnees_Propres", index=False)

print("Export termine : reports/resultats.csv et reports/rapport.xlsx")