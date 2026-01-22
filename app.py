import streamlit as st

# --- CONFIGURATION DU SITE ---
st.set_page_config(
    page_title="Ton Nom | Ingénierie IA",
    page_icon="🏗️",
    layout="wide" # On passe en mode 'large' pour faire plus pro
)

# --- SIDEBAR (La barre de gauche) ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=100) # Logo temporaire
    st.title("Cabinet Conseil")
    st.write("Expertise Centralienne au service de votre PME.")
    
    st.divider()
    
    st.write("📍 **Base:** Lille / Remote")
    st.write("📧 **Contact:** hello@ton-domaine.com")
    st.write("📱 **Tel:** +33 6 00 00 00 00")
    
    st.divider()
    st.caption("© 2025 - Architecture Logicielle")

# --- CORPS PRINCIPAL ---

# 1. Hero Section
col_hero_1, col_hero_2 = st.columns([2, 1]) # Colonne gauche 2x plus large

with col_hero_1:
    st.title("Transformez vos processus manuels en actifs numériques.")
    st.markdown("""
    Ne laissez plus l'administratif grignoter vos marges.
    Je conçois des **architectures d'automatisation robustes** pour les PME exigeantes.
    """)

# 2. Le Simulateur (Redesign)
st.markdown("---")
st.subheader("💸 Combien perdez-vous actuellement ?")

# Cadre gris pour le calculateur
with st.container(border=True):
    c1, c2, c3 = st.columns(3)
    
    employees = c1.number_input("Nombre d'employés Admin", value=5, step=1)
    hours = c2.slider("Heures perdues / semaine / pers.", 1, 20, 8)
    rate = c3.number_input("Coût horaire moyen (€)", value=45)

    # Calculs
    loss = employees * hours * rate * 47
    gain = loss * 0.70

    # Affichage dynamique
    col_res1, col_res2, col_res3 = st.columns(3)
    col_res1.metric("Perte Annuelle", f"{loss:,.0f} €", delta_color="inverse")
    col_res2.metric("Gain Estimé (70%)", f"{gain:,.0f} €")
    
    # Le bouton qui ouvre les mails
    contact_subject = f"Demande d'audit - Perte estimée {loss}E"
    contact_body = f"Bonjour, j'ai estimé une perte de {loss} euros sur mon entreprise. Pouvons-nous échanger ?"
    mailto_link = f"mailto:ton-email@gmail.com?subject={contact_subject}&body={contact_body}"
    
    col_res3.write("") # Espace pour aligner le bouton
    col_res3.write("") 
    col_res3.link_button("👉 Demander mon Audit", mailto_link, type="primary")

# 3. La Preuve de Valeur (Bento Grid simplifié)
st.markdown("---")
st.subheader("Pourquoi passer par un Ingénieur ?")

col_a, col_b, col_c = st.columns(3)

with col_a:
    st.info("**Pas de Bricolage**")
    st.write("Je ne vends pas des scripts qui cassent. Je vends une architecture maintenable et documentée.")

with col_b:
    st.success("**Approche Systémique**")
    st.write("Analyse des flux (Input/Output). Sécurisation des données. Respect du RGPD.")

with col_c:
    st.warning("**Vision ROI**")
    st.write("Chaque ligne de code doit servir la rentabilité de votre entreprise. Pas de gadget.")