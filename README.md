# Suivi des performances marketing

## Description

Application Python permettant d'analyser les performances marketing à partir de 200 événements fictifs répartis sur quatre canaux : Facebook, Instagram, Google Ads et Email.

## Équipe

- Sanaa : traitement et analyse des données.
- Salma : visualisation et reporting automatisé.

## Fonctionnalités analytiques

- Génération des données fictives.
- Suppression des doublons.
- Reconstitution des parcours clients.
- Détection des anomalies.
- Calcul des taux de conversion.
- Comparaison First Touch et Last Touch.
- Calcul du coût par acquisition (CPA).

## Installation

```bash
python -m pip install -r requirements.txt
```

## Exécution de l'analyse

```bash
python main.py
```

## Génération de nouvelles données (facultative)

```bash
python analytics/generate_data.py
python main.py
```

## Validation

- Achat sans visite : détecté.
- Attribution multicanal : validée.
- Suppression des doublons : validée.

## Technologies

Python, Pandas, Git et GitHub.