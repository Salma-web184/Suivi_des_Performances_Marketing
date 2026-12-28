import io
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

st.set_page_config(
    page_title="M-Analytics - Dashboard Marketing",
    page_icon="📊",
    layout="wide"
)

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

def carte_kpi(titre, valeur, badge, classe_badge):
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">{titre}</div>
            <div class="kpi-row">
                <div class="kpi-value">{valeur}</div>
                <span class="{classe_badge}">{badge}</span>
            </div>
        </div>
    """, unsafe_allow_html=True)

def recalculer_donnees(events_clean, couts_base):
    df = events_clean.copy()
    if "timestamp" in df.columns:
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
        df = df.sort_values(by=["user_id", "timestamp"])

    lignes_parcours = []
    first_touch_counts = {}
    last_touch_counts = {}

    for user_id, groupe in df.groupby("user_id"):
        evenements = list(groupe["evenement"])
        canaux = list(groupe["canal"])

        a_visite = "visite" in evenements
        a_achat = "achat" in evenements

        if a_achat and not a_visite:
            lignes_parcours.append({"user_id": user_id, "statut": "anormal"})
        else:
            lignes_parcours.append({"user_id": user_id, "statut": "normal"})
            if a_achat:
                ft_canal = canaux[0]
                lt_canal = canaux[-1]
                first_touch_counts[ft_canal] = first_touch_counts.get(ft_canal, 0) + 1
                last_touch_counts[lt_canal] = last_touch_counts.get(lt_canal, 0) + 1

    parcours_df = pd.DataFrame(lignes_parcours) if lignes_parcours else pd.DataFrame(columns=["user_id", "statut"])

    tous_canaux = list(df["canal"].unique())
    lignes_metrics = []
    for canal in tous_canaux:
        ft = first_touch_counts.get(canal, 0)
        lt = last_touch_counts.get(canal, 0)
        cout = couts_base.get(canal, 0)
        cpa_ft = round(cout / ft, 2) if ft > 0 and cout > 0 else 0
        cpa_lt = round(cout / lt, 2) if lt > 0 and cout > 0 else 0
        lignes_metrics.append({
            "canal": canal,
            "cout": cout,
            "first_touch": ft,
            "last_touch": lt,
            "ecart": lt - ft,
            "cpa_first_touch": cpa_ft,
            "cpa_last_touch": cpa_lt
        })

    metrics_df = pd.DataFrame(lignes_metrics)
    return parcours_df, metrics_df

with st.sidebar:
    st.markdown("### 🔷 M-Analytics")
    st.caption("NAVIGATION")
    st.divider()

    fichier_importe = st.file_uploader(
        "📂 Importer votre propre CSV",
        type=["csv"],
        help="Format attendu : user_id, canal, evenement, timestamp"
    )

    metrics_base = pd.read_csv("data/metrics.csv")
    couts_par_canal = dict(zip(metrics_base["canal"], metrics_base["cout"])) if "cout" in metrics_base.columns else {}

    if fichier_importe is not None:
        events_raw = pd.read_csv(fichier_importe)
        events_clean = events_raw.drop_duplicates()
        parcours, metrics = recalculer_donnees(events_clean, couts_par_canal)
        st.success(f"Fichier analyse : {len(events_clean)} lignes propres")
    else:
        events_raw = pd.read_csv("data/events.csv")
        events_clean = pd.read_csv("data/events_clean.csv")
        parcours = pd.read_csv("data/parcours.csv")
        metrics = metrics_base

    canaux_dispo = list(events_clean["canal"].unique())
    canaux_choisis = st.multiselect(
        "Multiselect Channels",
        canaux_dispo,
        default=canaux_dispo
    )

    categorie = st.selectbox(
        "Category",
        ["Tous", "visite", "inscription", "achat"]
    )

    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        metrics.to_excel(writer, sheet_name="Metriques_CPA", index=False)
        parcours.to_excel(writer, sheet_name="Parcours_Anomalies", index=False)
        events_clean.to_excel(writer, sheet_name="Evenements_Propres", index=False)
    buffer.seek(0)

    nom_fichier = "rapport_importe.xlsx" if fichier_importe is not None else "rapport.xlsx"

    st.divider()
    st.download_button(
        label="📥 Export Excel Report (.xlsx)",
        data=buffer,
        file_name=nom_fichier,
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )

events_f = events_clean[events_clean["canal"].isin(canaux_choisis)]
if categorie != "Tous":
    events_f = events_f[events_f["evenement"] == categorie]

metrics_f = metrics[metrics["canal"].isin(canaux_choisis)]

nb_doublons = len(events_raw) - len(events_clean)
nb_anomalies = int((parcours["statut"] == "anormal").sum()) if not parcours.empty else 0
anomalies_ids = list(parcours[parcours["statut"] == "anormal"]["user_id"]) if nb_anomalies > 0 else []
texte_alerte = f"Alert: {anomalies_ids[0]}" if nb_anomalies == 1 else f"{nb_anomalies} Alertes" if nb_anomalies > 1 else "OK"

visiteurs = int((events_f["evenement"] == "visite").sum())
inscrits = int((events_f["evenement"] == "inscription").sum())
acheteurs_valides = int(metrics_f["first_touch"].sum()) if categorie in ["Tous", "achat"] else 0

taux_inscr = round((inscrits / visiteurs) * 100, 1) if visiteurs > 0 else 0
taux_achat_depuis_inscr = round((acheteurs_valides / inscrits) * 100, 1) if inscrits > 0 else 0
taux_global = round((acheteurs_valides / visiteurs) * 100, 1) if visiteurs > 0 else 0
heure_actuelle = datetime.now().strftime("%H:%M")

st.markdown(f"""
    <div class="header-card">
        <div class="header-title">Marketing Performance & Attribution Dashboard</div>
        <div class="header-sub">
            B2 Marketing Analytics - Multi-Touch Attribution & CPA Analysis
            <span class="live-badge">🕒 Live time: {heure_actuelle}</span>
        </div>
    </div>
""", unsafe_allow_html=True)

st.markdown("###### TOP ROW - KEY METRICS CARDS")
c1, c2, c3, c4, c5 = st.columns(5)

with c1:
    carte_kpi("📊 Traffic / Visites", visiteurs, "↗ Visiteurs", "badge-blue")
with c2:
    carte_kpi("👤 Inscriptions", inscrits, f"↗ {taux_inscr}% Conv.", "badge-blue")
with c3:
    carte_kpi("🛒 Achats (Conversions)", acheteurs_valides, f"↗ {taux_global}% Global", "badge-green")
with c4:
    carte_kpi("🗑️ Doublons Supprimes", nb_doublons, "Cleaned", "badge-gray")
with c5:
    carte_kpi("⚠️ Parcours Anormaux", nb_anomalies, texte_alerte, "badge-red" if nb_anomalies > 0 else "badge-green")

st.write("")

g1, d1 = st.columns(2)

with g1:
    with st.container(border=True):
        st.markdown("**Multi-Touch Attribution Comparison**")
        fig, ax = plt.subplots(figsize=(6, 3.2))
        x = range(len(metrics_f))
        w = 0.35
        b1 = ax.bar([i - w/2 for i in x], metrics_f["first_touch"], width=w, label="First Touch", color="#2563EB")
        b2 = ax.bar([i + w/2 for i in x], metrics_f["last_touch"], width=w, label="Last Touch", color="#F59E0B")
        ax.set_xticks(list(x))
        ax.set_xticklabels(metrics_f["canal"])
        ax.bar_label(b1, padding=2, fontsize=8)
        ax.bar_label(b2, padding=2, fontsize=8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.15))
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

with d1:
    with st.container(border=True):
        st.markdown("**CPA par Canal (DH)**")
        fig, ax = plt.subplots(figsize=(6, 3.2))
        x = range(len(metrics_f))
        w = 0.35
        cpa_ft = metrics_f["cpa_first_touch"].fillna(0)
        cpa_lt = metrics_f["cpa_last_touch"].fillna(0)
        b1 = ax.bar([i - w/2 for i in x], cpa_ft, width=w, label="CPA First Touch", color="#2563EB")
        b2 = ax.bar([i + w/2 for i in x], cpa_lt, width=w, label="CPA Last Touch", color="#F59E0B")
        ax.set_xticks(list(x))
        ax.set_xticklabels(metrics_f["canal"])
        ax.bar_label(b1, fmt="%.1f", padding=2, fontsize=8)
        ax.bar_label(b2, fmt="%.1f", padding=2, fontsize=8)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.15))
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

g2, d2 = st.columns(2)

with g2:
    with st.container(border=True):
        st.markdown("**Tunnel de Conversion (Visites → Inscriptions → Achats)**")
        fig, ax = plt.subplots(figsize=(6, 3.0))
        etapes = ["Visites", "Inscriptions", "Achats"]
        valeurs = [visiteurs, inscrits, acheteurs_valides]
        couleurs = ["#1D4ED8", "#3B82F6", "#10B981"]
        barres = ax.bar(etapes, valeurs, color=couleurs, width=0.5)
        ax.bar_label(barres, padding=4, fontsize=10, fontweight="bold")
        max_val = max(valeurs) if max(valeurs) > 0 else 1
        ax.text(0.5, max_val*0.5, f"{taux_inscr}%\nInscription", ha="center", va="center", fontsize=9, color="#1E293B", bbox=dict(boxstyle="round,pad=0.3", facecolor="#EFF6FF", edgecolor="#BFDBFE"))
        ax.text(1.5, max_val*0.35, f"{taux_achat_depuis_inscr}%\nAchat", ha="center", va="center", fontsize=9, color="#1E293B", bbox=dict(boxstyle="round,pad=0.3", facecolor="#ECFDF5", edgecolor="#A7F3D0"))
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.set_yticks([])
        plt.tight_layout()
        st.pyplot(fig)
        plt.close()

with d2:
    with st.container(border=True):
        st.markdown("**Detail des Metriques & CPA par Canal**")
        st.dataframe(metrics_f, use_container_width=True, hide_index=True)
        if nb_anomalies > 0:
            liste_ids = ", ".join(map(str, anomalies_ids))
            st.warning(f"⚠️ Alerte Anomalie : {nb_anomalies} utilisateur(s) ({liste_ids}) a effectue un achat sans visite prealable.")

if categorie != "Tous" or fichier_importe is not None:
    with st.container(border=True):
        titre_tableau = f"Apercu des evenements filtres : {categorie}" if categorie != "Tous" else "Apercu du fichier CSV importe"
        st.markdown(f"**{titre_tableau} ({len(events_f)} lignes)**")
        st.dataframe(events_f, use_container_width=True, hide_index=True)