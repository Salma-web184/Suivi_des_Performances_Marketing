import subprocess
import sys

fichiers = [
    "analytics/cleaning.py",
    "analytics/journey.py",
    "analytics/conversion.py",
    "analytics/attribution.py",
    "analytics/metrics.py",
    "tests/test_analytics.py"
]

for fichier in fichiers:
    print("\nExecution :", fichier)

    subprocess.run([sys.executable, fichier], check=True)

print("\nAnalyse terminee avec succes !")