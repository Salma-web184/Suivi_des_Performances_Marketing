import pandas as pd

events = pd.read_csv("data/events.csv")
clean = pd.read_csv("data/events_clean.csv")
parcours = pd.read_csv("data/parcours.csv")
attribution = pd.read_csv("data/attribution.csv")

# Test 1 : achat sans visite
assert parcours.loc[
    parcours["user_id"] == "TEST001", "statut"
].iloc[0] == "anormal"

print("Test 1 : OK")

# Test 2 : attribution multicanal
client = attribution[attribution["user_id"] == "TEST002"]

assert client["first_touch"].iloc[0] == "Facebook"
assert client["last_touch"].iloc[0] == "Instagram"

print("Test 2 : OK")

# Test 3 : suppression du doublon
assert len(events) == 200
assert len(clean) == 199
assert clean.duplicated().sum() == 0

assert len(clean[
    (clean["user_id"] == "TEST002") &
    (clean["evenement"] == "achat")
]) == 1

print("Test 3 : OK")

print("Tous les tests sont réussis !")