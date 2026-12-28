import smtplib
from email.message import EmailMessage
import pandas as pd

ENVOYER_EMAIL = False
EMAIL_EXPEDITEUR = "ton_email@gmail.com"
MOT_DE_PASSE = "ton_mot_de_passe_application"
EMAIL_DESTINATAIRE = "destinataire@gmail.com"

parcours = pd.read_csv("data/parcours.csv")
metrics = pd.read_csv("data/metrics.csv")

anomalies = parcours[parcours["statut"] == "anormal"]
nb_anomalies = len(anomalies)

sujet = f"Rapport Marketing - {nb_anomalies} anomalie(s) detectee(s)"

corps = f"""Bonjour,

Voici le resume automatique de l'analyse marketing :
- Parcours anormaux detectes (ex: achat sans visite) : {nb_anomalies}
- Total achats First Touch : {int(metrics["first_touch"].sum())}
- Total achats Last Touch : {int(metrics["last_touch"].sum())}

Le rapport detaille est joint a cet e-mail (reports/rapport.xlsx).
"""

if nb_anomalies > 0:
    corps += "\nALERTE ANOMALIE :\n"
    corps += anomalies[["user_id", "statut"]].to_string(index=False)

if not ENVOYER_EMAIL:
    print("--- APERCU DE L'EMAIL ---")
    print("Sujet :", sujet)
    print(corps)
else:
    msg = EmailMessage()
    msg["Subject"] = sujet
    msg["From"] = EMAIL_EXPEDITEUR
    msg["To"] = EMAIL_DESTINATAIRE
    msg.set_content(corps)

    with open("reports/rapport.xlsx", "rb") as f:
        msg.add_attachment(
            f.read(),
            maintype="application",
            subtype="vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            filename="rapport.xlsx"
        )

    # Mot de passe d'application Gmail requis si la validation en 2 étapes est active
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(EMAIL_EXPEDITEUR, MOT_DE_PASSE)
        smtp.send_message(msg)

    print("E-mail envoye avec succes !")