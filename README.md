# Suivi des performances marketing

## Description

Application Python permettant d'analyser les performances marketing à partir de 200 événements fictifs répartis sur quatre canaux : Facebook, Instagram, Google Ads et Email.

## Équipe

- Sanaa AHHTTAB: traitement et analyse des données.
- Salma BEN LAMGHAR: visualisation, dashboard interactif et reporting automatisé.

## Fonctionnalités analytiques

- Génération des données fictives.
- Suppression des doublons.
- Reconstitution des parcours clients.
- Détection des anomalies.
- Calcul des taux de conversion.
- Comparaison First Touch et Last Touch.
- Calcul du coût par acquisition (CPA).

## Visualisation & Reporting (Salma)

- Tableau de bord interactif Streamlit (style séparé dans `style.css`).
- Cartes KPI et graphiques (First Touch vs Last Touch, CPA, Tunnel de conversion).
- Filtres dynamiques (canaux et catégories d'événements) avec affichage complet des lignes filtrées.
- Import CSV en direct: recalcule automatiquement les KPI, anomalies, attribution et CPA sur tout nouveau fichier.
- Export Excel dynamique (`.xlsx`) et génération des graphiques/alertes e-mail (`exportation.py`, `visualisation.py`, `emails.py`).

## Installation

```bash
python -m pip install -r requirements.txt
```

## Exécution de l'analyse

```bash
python main.py
```
## Lancement du tableau de bord

```bash
python -m streamlit run app.py
```

## Génération de nouvelles données (facultative)

```bash
python analytics/generate_data.py
python main.py
```
## Alertes par e-mail (mode aperçu par défaut)

```bash
python emails.py
```
- Par défaut, l'e-mail s'affiche uniquement dans le terminal (ENVOYER_EMAIL = False).
- Pour l'envoyer réellement avec le rapport reports/rapport.xlsx en pièce jointe, passez ENVOYER_EMAIL = True dans emails.py et renseignez votre adresse Gmail ainsi qu'un mot de passe d'application Gmail.  

## Validation

- Achat sans visite : détecté.
- Attribution multicanal : validée.
- Suppression des doublons : validée.
- Dashboard interactif, import CSV et export Excel : validés.

## Technologies

Python, Pandas, Streamlit, Matplotlib, OpenPyXL, smtplib, Git et GitHub.
