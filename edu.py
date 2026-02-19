import streamlit as st # pyright: ignore[reportMissingImports]
from db import *
import base64
import os
try:
    import pandas as pd # pyright: ignore[reportMissingModuleSource]
    import plotly.express as px # pyright: ignore[reportMissingImports]
    import plotly.graph_objects as go # pyright: ignore[reportMissingImports]
except ImportError:
    st.error("Veuillez installer les dépendances: pip install pandas plotly")
    st.stop()
from datetime import datetime, timedelta


st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 2rem;
        color: #1f2937;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 12px;
        color: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .course-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #667eea;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        margin-bottom: 1rem;
        transition: transform 0.2s;
    }
    .course-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 2rem;
        font-weight: 600;
    }
    .matiere-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 0.25rem;
    }
</style>
""", unsafe_allow_html=True)

if "user" not in st.session_state:
    st.session_state.user = None
if "selected_matiere" not in st.session_state:
    st.session_state.selected_matiere = None


def login():
    st.markdown("<h2 style='text-align: center; margin-bottom: 2rem;'> Connexion</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    username = col2.text_input("Nom d'utilisateur", key="login_username", placeholder="Entrez votre nom d'utilisateur")
    password = col2.text_input("Mot de passe", type="password", key="login_password", placeholder="Entrez votre mot de passe")

    if col2.button("Se connecter", key="login_button", use_container_width=True):
        user = get_user(username)
        if user:
            
            user = dict(user)
            
            # Debug
            col2.write(f"DEBUG - User trouvé: {username}, Role: {user.get('role', 'N/A')}")
            
            if user["password"] == password:
                st.session_state.user = user
                st.success("Connexion réussie")
                st.rerun()
            else:
                st.error("Mot de passe incorrect")
        else:
            st.error("Utilisateur non trouvé")


def register():
    st.markdown("<h2 style='text-align: center; margin-bottom: 2rem;'> Inscription</h2>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    username = col2.text_input("Nom d'utilisateur", key="register_username", placeholder="Choisissez un nom d'utilisateur")
    password = col2.text_input("Mot de passe", type="password", key="register_password", placeholder="Choisissez un mot de passe")
    confirm = col2.text_input("Confirmer le mot de passe", type="password", key="register_confirm", placeholder="Confirmez votre mot de passe")
    role = col2.selectbox("Rôle", ["admin", "student", "professeur"], key="register_role")

    if col2.button("Créer le compte", key="register_button", use_container_width=True):
        if password != confirm:
            st.error("Les mots de passe ne correspondent pas")
            return
        create_user(username, password, role)
        st.success("Compte créé avec succès")

import pandas as pd # pyright: ignore[reportMissingModuleSource]
from datetime import datetime
from db import get_conn

def export_statistics_to_csv():
    conn = get_conn()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    global_stats = pd.read_sql_query("""
        SELECT 
            'Total Cours' as Métrique,
            COUNT(*) as Valeur
        FROM cours
        UNION ALL
        SELECT 'Total Consultations', COUNT(*) FROM consultations
        UNION ALL
        SELECT 'Total Likes', COUNT(*) FROM likes
        UNION ALL
        SELECT 'Total Reviews', COUNT(*) FROM reviews
        UNION ALL
        SELECT 'Total Étudiants', COUNT(*) FROM users WHERE role='student'
        UNION ALL
        SELECT 'Total Professeurs', COUNT(*) FROM professeurs WHERE actif=1
    """, conn)
    global_stats.to_csv(f'export_statistiques_globales_{timestamp}.csv', index=False, encoding='utf-8-sig')
    
    cours_stats = pd.read_sql_query("""
        SELECT 
            c.id as ID_Cours,
            c.titre as Titre,
            m.nom as Matière,
            p.nom || ' ' || p.prenom as Professeur,
            c.niveau as Niveau,
            c.type_contenu as Type,
            c.duree_minutes as Durée_Minutes,
            COALESCE(s.total_consultations, 0) as Consultations,
            COALESCE(s.total_likes, 0) as Likes,
            COALESCE(s.total_reviews, 0) as Nombre_Avis,
            COALESCE(s.note_moyenne, 0) as Note_Moyenne,
            COALESCE(s.duree_moyenne_minutes, 0) as Durée_Moyenne_Consultation,
            c.date_ajout as Date_Ajout
        FROM cours c
        JOIN matieres m ON c.matiere_id = m.id
        JOIN professeurs p ON c.professeur_id = p.id
        LEFT JOIN statistiques s ON c.id = s.cours_id
        ORDER BY s.total_consultations DESC
    """, conn)
    cours_stats.to_csv(f'export_cours_détaillé_{timestamp}.csv', index=False, encoding='utf-8-sig')
    
    top_cours = pd.read_sql_query("""
        SELECT 
            c.titre as Cours,
            m.nom as Matière,
            p.nom || ' ' || p.prenom as Professeur,
            s.total_consultations as Consultations,
            s.note_moyenne as Note,
            s.total_reviews as Avis
        FROM cours c
        JOIN matieres m ON c.matiere_id = m.id
        JOIN professeurs p ON c.professeur_id = p.id
        JOIN statistiques s ON c.id = s.cours_id
        WHERE s.total_consultations > 0
        ORDER BY s.total_consultations DESC
        LIMIT 20
    """, conn)
    top_cours.to_csv(f'export_top_20_cours_{timestamp}.csv', index=False, encoding='utf-8-sig')

    prof_stats = pd.read_sql_query("""
        SELECT 
            p.nom || ' ' || p.prenom as Professeur,
            p.email as Email,
            COUNT(DISTINCT c.id) as Nombre_Cours,
            COALESCE(SUM(s.total_consultations), 0) as Total_Consultations,
            COALESCE(SUM(s.total_likes), 0) as Total_Likes,
            COALESCE(AVG(s.note_moyenne), 0) as Note_Moyenne,
            COALESCE(SUM(s.total_reviews), 0) as Total_Avis
        FROM professeurs p
        LEFT JOIN cours c ON p.id = c.professeur_id
        LEFT JOIN statistiques s ON c.id = s.cours_id
        WHERE p.actif = 1
        GROUP BY p.id, p.nom, p.prenom, p.email
        ORDER BY Total_Consultations DESC
    """, conn)
    prof_stats.to_csv(f'export_performance_professeurs_{timestamp}.csv', index=False, encoding='utf-8-sig')
    
    matiere_stats = pd.read_sql_query("""
        SELECT 
            m.nom as Matière,
            m.description as Description,
            COUNT(c.id) as Nombre_Cours,
            COALESCE(SUM(s.total_consultations), 0) as Total_Consultations,
            COALESCE(AVG(s.note_moyenne), 0) as Note_Moyenne
        FROM matieres m
        LEFT JOIN cours c ON m.id = c.matiere_id
        LEFT JOIN statistiques s ON c.id = s.cours_id
        WHERE m.actif = 1
        GROUP BY m.id, m.nom, m.description
        ORDER BY Nombre_Cours DESC
    """, conn)
    matiere_stats.to_csv(f'export_statistiques_matières_{timestamp}.csv', index=False, encoding='utf-8-sig')
    
    recent_activity = pd.read_sql_query("""
        SELECT 
            DATE(cons.date_consultation) as Date,
            COUNT(*) as Nombre_Consultations,
            COUNT(DISTINCT cons.cours_id) as Cours_Différents,
            AVG(cons.duree_secondes)/60 as Durée_Moyenne_Minutes
        FROM consultations cons
        WHERE cons.date_consultation >= date('now', '-30 days')
        GROUP BY DATE(cons.date_consultation)
        ORDER BY Date DESC
    """, conn)
    recent_activity.to_csv(f'export_activité_30jours_{timestamp}.csv', index=False, encoding='utf-8-sig')

    reviews_detail = pd.read_sql_query("""
        SELECT 
            c.titre as Cours,
            m.nom as Matière,
            r.note_etoiles as Note,
            r.commentaire as Commentaire,
            r.date_review as Date,
            r.utile_count as Votes_Utiles
        FROM reviews r
        JOIN cours c ON r.cours_id = c.id
        JOIN matieres m ON c.matiere_id = m.id
        ORDER BY r.date_review DESC
    """, conn)
    reviews_detail.to_csv(f'export_avis_détaillés_{timestamp}.csv', index=False, encoding='utf-8-sig')
    
    conn.close()
    
    return [
        f'export_statistiques_globales_{timestamp}.csv',
        f'export_cours_détaillé_{timestamp}.csv',
        f'export_top_20_cours_{timestamp}.csv',
        f'export_performance_professeurs_{timestamp}.csv',
        f'export_statistiques_matières_{timestamp}.csv',
        f'export_activité_30jours_{timestamp}.csv',
        f'export_avis_détaillés_{timestamp}.csv'
    ]

def add_export_section_to_admin():
    """Add export functionality to admin dashboard"""
    st.markdown("---")
    st.subheader("📥 Exporter les statistiques")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.info("Exportez toutes les statistiques de la plateforme en fichiers CSV")
    
    with col2:
        if st.button(" Exporter tout", use_container_width=True):
            with st.spinner("Génération des fichiers CSV..."):
                files = export_statistics_to_csv()
                st.success(f" {len(files)} fichiers exportés avec succès!")
                
                for file in files:
                    st.caption(f"✓ {file}")
                
                st.balloons()
    
    st.markdown("---")
# ---------------- ADMIN DASHBOARD ----------------
def admin_dashboard():
    st.markdown("<h1 class='main-header'>Tableau de bord Administrateur</h1>", unsafe_allow_html=True)
    
    # Button to refresh statistics
    if st.button(" Recalculer les statistiques", key="refresh_stats"):
        conn = get_conn()
        conn.execute("DELETE FROM statistiques")
        conn.execute("""
            INSERT INTO statistiques
            (cours_id, total_consultations, total_likes, total_reviews,
             note_moyenne, duree_moyenne_minutes, popularite_score)
            SELECT
                c.id,
                (SELECT COUNT(*) FROM consultations WHERE cours_id = c.id),
                (SELECT COUNT(*) FROM likes WHERE cours_id = c.id),
                (SELECT COUNT(*) FROM reviews WHERE cours_id = c.id),
                (SELECT AVG(note_etoiles) FROM reviews WHERE cours_id = c.id),
                (SELECT AVG(duree_secondes)/60 FROM consultations WHERE cours_id = c.id),
                (SELECT COUNT(*) FROM consultations WHERE cours_id = c.id) * 1.0
            FROM cours c
        """)
        conn.commit()
        conn.close()
        st.success("Statistiques recalculées!")
        st.rerun()
    
    st.markdown("---")
    
    
    st.subheader(" Exporter les statistiques")

    col1, col2 = st.columns([3, 1])

    with col1:
        st.info("Exportez toutes les statistiques de la plateforme en fichiers CSV")
    with col2:
        if st.button(" Exporter tout", use_container_width=True):
            with st.spinner("Génération des fichiers CSV..."):
                files = export_statistics_to_csv()
                st.success(f"fichiers exportés avec succès!")
                
                
    


    # Get statistics
    conn = get_conn()
    
    # Overview metrics
    total_cours = conn.execute("SELECT COUNT(*) as count FROM cours").fetchone()['count']
    total_students = conn.execute("SELECT COUNT(*) as count FROM users WHERE role='student'").fetchone()['count']
    total_profs = conn.execute("SELECT COUNT(*) as count FROM professeurs WHERE actif=1").fetchone()['count']
    total_consultations = conn.execute("SELECT COUNT(*) as count FROM consultations").fetchone()['count']
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Cours", total_cours, delta="Actifs")
    with col2:
        st.metric("Étudiants", total_students, delta="Inscrits")
    with col3:
        st.metric("Professeurs", total_profs, delta="Actifs")
    with col4:
        st.metric("Consultations", total_consultations, delta="Total")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Distribution des cours par matière")
        matiere_stats = pd.read_sql_query("""
            SELECT m.nom, COUNT(c.id) as nombre_cours
            FROM matieres m
            LEFT JOIN cours c ON m.id = c.matiere_id
            GROUP BY m.id, m.nom
            ORDER BY nombre_cours DESC
        """, conn)
        
        fig = px.bar(matiere_stats, x='nom', y='nombre_cours', 
                     color='nombre_cours',
                     color_continuous_scale='viridis',
                     labels={'nom': 'Matière', 'nombre_cours': 'Nombre de cours'})
        fig.update_layout(showlegend=False, height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Distribution par niveau")
        niveau_stats = pd.read_sql_query("""
            SELECT niveau, COUNT(*) as count
            FROM cours
            GROUP BY niveau
        """, conn)
        
        fig = px.pie(niveau_stats, values='count', names='niveau',
                     color_discrete_sequence=px.colors.sequential.Viridis)
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Top courses
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Top 10 cours les plus consultés")
        top_cours = pd.read_sql_query("""
            SELECT c.titre, s.total_consultations, m.nom as matiere
            FROM cours c
            JOIN statistiques s ON c.id = s.cours_id
            JOIN matieres m ON c.matiere_id = m.id
            WHERE s.total_consultations > 0
            ORDER BY s.total_consultations DESC
            LIMIT 10
        """, conn)
        
        if not top_cours.empty:
            fig = px.bar(top_cours, x='total_consultations', y='titre',
                        orientation='h',
                        color='total_consultations',
                        color_continuous_scale='blues',
                        labels={'titre': 'Cours', 'total_consultations': 'Consultations'})
            fig.update_layout(showlegend=False, height=400, yaxis={'categoryorder':'total ascending'})
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Aucune consultation enregistrée pour le moment")
    
    with col2:
        st.subheader("Top 10 cours les mieux notés")
        top_rated = pd.read_sql_query("""
            SELECT c.titre, s.note_moyenne, s.total_reviews, m.nom as matiere
            FROM cours c
            JOIN statistiques s ON c.id = s.cours_id
            JOIN matieres m ON c.matiere_id = m.id
            WHERE s.total_reviews > 0
            ORDER BY s.note_moyenne DESC
            LIMIT 10
        """, conn)
        
        if not top_rated.empty:
            fig = px.bar(top_rated, x='note_moyenne', y='titre',
                        orientation='h',
                        color='note_moyenne',
                        color_continuous_scale='greens',
                        labels={'titre': 'Cours', 'note_moyenne': 'Note moyenne'})
            fig.update_layout(showlegend=False, height=400, yaxis={'categoryorder':'total ascending'})
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Aucun avis enregistré pour le moment")
    
    st.markdown("---")
    
    st.subheader("Activité des consultations (30 derniers jours)")
    activity = pd.read_sql_query("""
        SELECT DATE(date_consultation) as date, COUNT(*) as consultations
        FROM consultations
        GROUP BY DATE(date_consultation)
        ORDER BY date
    """, conn)
    
    if not activity.empty:
        fig = px.line(activity, x='date', y='consultations',
                     labels={'date': 'Date', 'consultations': 'Consultations'},
                     markers=True)
        fig.update_traces(line_color='#667eea', line_width=3)
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Aucune activité enregistrée pour le moment. Les consultations seront affichées ici.")
    
    st.markdown("---")
    st.subheader("Performance des professeurs")
    prof_stats = pd.read_sql_query("""
        SELECT 
            p.nom || ' ' || p.prenom as professeur,
            COUNT(DISTINCT c.id) as nombre_cours,
            COALESCE(SUM(s.total_consultations), 0) as total_consultations,
            COALESCE(AVG(s.note_moyenne), 0) as note_moyenne
        FROM professeurs p
        LEFT JOIN cours c ON p.id = c.professeur_id
        LEFT JOIN statistiques s ON c.id = s.cours_id
        WHERE p.actif = 1
        GROUP BY p.id, p.nom, p.prenom
        ORDER BY total_consultations DESC
    """, conn)
    
    st.dataframe(prof_stats, use_container_width=True, hide_index=True)
    
    conn.close()

# etudiant

def student_dashboard():
    st.markdown("<h1 class='main-header'>Catalogue des cours</h1>", unsafe_allow_html=True)
    
    conn = get_conn()
    
    if 'selected_course' in st.session_state:
        cours = conn.execute("""
            SELECT 
                c.id, c.titre, c.description, c.niveau, c.type_contenu,
                c.duree_minutes, c.mots_cles, c.fichier_path, c.fichier_nom, c.url_externe,
                m.nom as matiere,
                p.nom || ' ' || p.prenom as professeur,
                COALESCE(s.total_consultations, 0) as consultations,
                COALESCE(s.note_moyenne, 0) as note,
                COALESCE(s.total_reviews, 0) as reviews
            FROM cours c
            JOIN matieres m ON c.matiere_id = m.id
            JOIN professeurs p ON c.professeur_id = p.id
            LEFT JOIN statistiques s ON c.id = s.cours_id
            WHERE c.id = ?
        """, (st.session_state.selected_course,)).fetchone()
        
        show_course_detail(cours, conn)
        conn.close()
        return
    
    with st.sidebar:
        st.markdown("### Filtres")
        
        matieres = get_matieres()
        selected_matiere = st.selectbox(
            "Matière",
            options=[None] + matieres,
            format_func=lambda x: "Toutes les matières" if x is None else x["nom"],
            key="matiere_filter"
        )
        
        niveau_filter = st.multiselect(
            "Niveau",
            options=["debutant", "intermediaire", "avance"],
            default=[]
        )
        
        type_filter = st.multiselect(
            "Type de contenu",
            options=["cours", "exercice", "projet", "video", "document"],
            default=[]
        )
        
        search_query = st.text_input("Rechercher", placeholder="Titre, mots-clés...")
    
    query = """
        SELECT 
            c.id, c.titre, c.description, c.niveau, c.type_contenu,
            c.duree_minutes, c.mots_cles, c.fichier_path, c.fichier_nom, c.url_externe,
            m.nom as matiere,
            p.nom || ' ' || p.prenom as professeur,
            COALESCE(s.total_consultations, 0) as consultations,
            COALESCE(s.note_moyenne, 0) as note,
            COALESCE(s.total_reviews, 0) as reviews
        FROM cours c
        JOIN matieres m ON c.matiere_id = m.id
        JOIN professeurs p ON c.professeur_id = p.id
        LEFT JOIN statistiques s ON c.id = s.cours_id
        WHERE 1=1
    """
    
    params = []
    
    if selected_matiere:
        query += " AND c.matiere_id = ?"
        params.append(selected_matiere["id"])
    
    if niveau_filter:
        placeholders = ','.join('?' * len(niveau_filter))
        query += f" AND c.niveau IN ({placeholders})"
        params.extend(niveau_filter)
    
    if type_filter:
        placeholders = ','.join('?' * len(type_filter))
        query += f" AND c.type_contenu IN ({placeholders})"
        params.extend(type_filter)
    
    if search_query:
        query += " AND (c.titre LIKE ? OR c.mots_cles LIKE ?)"
        params.extend([f"%{search_query}%", f"%{search_query}%"])
    
    query += " ORDER BY s.total_consultations DESC"
    
    cours_list = conn.execute(query, params).fetchall()
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Cours disponibles", len(cours_list))
    with col2:
        total_duration = sum([c['duree_minutes'] or 0 for c in cours_list])
        st.metric("Durée totale", f"{total_duration // 60}h {total_duration % 60}min")
    with col3:
        avg_rating = sum([c['note'] for c in cours_list if c['note'] > 0]) / max(len([c for c in cours_list if c['note'] > 0]), 1)
        st.metric("Note moyenne", f"{avg_rating:.1f}/5")
    
    st.markdown("---")
    
    if not cours_list:
        st.info("Aucun cours trouvé avec les filtres sélectionnés")
    else:
        if not selected_matiere:
            matieres_dict = {}
            for cours in cours_list:
                if cours['matiere'] not in matieres_dict:
                    matieres_dict[cours['matiere']] = []
                matieres_dict[cours['matiere']].append(cours)
            
            for matiere_nom, cours_matiere in matieres_dict.items():
                with st.expander(f"📚 {matiere_nom} ({len(cours_matiere)} cours)", expanded=True):
                    for cours in cours_matiere[:5]:
                        display_course_card(cours, conn)
        else:
            for cours in cours_list:
                display_course_card(cours, conn)
    
    conn.close()


def display_course_card(cours, conn):
    with st.container():
        col1, col2 = st.columns([3, 1])
        
        with col1:
            st.markdown(f"### {cours['titre']}")
            st.markdown(f"*{cours['description']}*")
            
            badges = f"""
            <span class='matiere-badge' style='background-color: #e0e7ff; color: #4338ca;'>{cours['matiere']}</span>
            <span class='matiere-badge' style='background-color: #fef3c7; color: #92400e;'>{cours['niveau'].capitalize()}</span>
            <span class='matiere-badge' style='background-color: #dbeafe; color: #1e40af;'>{cours['type_contenu'].capitalize()}</span>
            """
            st.markdown(badges, unsafe_allow_html=True)
            
            col_a, col_b, col_c = st.columns(3)
            with col_a:
                st.caption(f"👨‍🏫 {cours['professeur']}")
            with col_b:
                st.caption(f"⏱️ {cours['duree_minutes']} min")
            with col_c:
                st.caption(f"👥 {cours['consultations']} vues")
        
        with col2:
            if cours['note'] > 0:
                st.metric("Note", f"{cours['note']:.1f}/5")
                st.caption(f"{cours['reviews']} avis")
            
            if st.button("Voir le cours", key=f"view_{cours['id']}", use_container_width=True):
                st.session_state.selected_course = cours['id']
                st.rerun()
        
        st.markdown("---")


def show_course_detail(cours, conn):
    if st.button("← Retour au catalogue", type="secondary"):
        if 'selected_course' in st.session_state:
            del st.session_state.selected_course
        st.rerun()
    
    st.markdown("---")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown(f"## {cours['titre']}")
        st.markdown(f"**{cours['description']}**")
        
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.info(f"**Matière:** {cours['matiere']}")
        with col_b:
            st.info(f"**Niveau:** {cours['niveau'].capitalize()}")
        with col_c:
            st.info(f"**Type:** {cours['type_contenu'].capitalize()}")
        
        st.markdown(f"**Professeur:** {cours['professeur']}")
        st.markdown(f"**Durée:** {cours['duree_minutes']} minutes")
        
        if cours['mots_cles']:
            st.markdown(f"**Mots-clés:** {cours['mots_cles']}")
        
        st.markdown("---")
        
        if cours['fichier_path']:
            st.markdown("### Contenu du cours")
            
            file_path = cours['fichier_path'].lstrip('/')
            
            if os.path.exists(file_path):
                try:
                    with open(file_path, "rb") as f:
                        pdf_bytes = f.read()
                        base64_pdf = base64.b64encode(pdf_bytes).decode('utf-8')
                    
                    pdf_viewer = f'''
                    <iframe src="data:application/pdf;base64,{base64_pdf}" 
                            width="100%" height="800" type="application/pdf"
                            style="border: 2px solid #e5e7eb; border-radius: 8px;">
                    </iframe>
                    '''
                    st.markdown(pdf_viewer, unsafe_allow_html=True)
                    
                    st.download_button(
                        label="Télécharger le PDF",
                        data=pdf_bytes,
                        file_name=cours['fichier_nom'],
                        mime="application/pdf",
                        use_container_width=True
                    )
                except Exception as e:
                    st.error(f"Erreur de chargement: {e}")
            else:
                st.error(f"Fichier introuvable: {file_path}")
                st.info("Assurez-vous que le dossier 'files' contient vos PDFs")
        
        elif cours['url_externe']:
            st.markdown("### Contenu externe")
            st.markdown(f"[Ouvrir le lien]({cours['url_externe']})")
    
    with col2:
        st.markdown("### Avis récents")
        
        reviews = conn.execute("""
            SELECT note_etoiles, commentaire, date_review, utile_count
            FROM reviews
            WHERE cours_id = ?
            ORDER BY date_review DESC
            LIMIT 5
        """, (cours['id'],)).fetchall()
        
        if reviews:
            for review in reviews:
                st.markdown(f"**{'⭐' * review['note_etoiles']}**")
                st.caption(review['date_review'])
                st.markdown(f"> {review['commentaire']}")
                st.caption(f"{review['utile_count']} utile")
                st.markdown("---")
        else:
            st.info("Aucun avis")
    
    conn.execute("""
        INSERT INTO consultations (cours_id, date_consultation, duree_secondes)
        VALUES (?, datetime('now'), ?)
    """, (cours['id'], 300))
    conn.commit()
    update_statistics(cours['id'])

# prof
def professor_dashboard(user):
    st.markdown("<h1 class='main-header'>Tableau de bord Professeur</h1>", unsafe_allow_html=True)
    
    conn = get_conn()
    prof_id = user['professeur_id']
    

    prof_info = conn.execute("""
        SELECT nom, prenom, email
        FROM professeurs
        WHERE id = ?
    """, (prof_id,)).fetchone()
    
    st.markdown(f"### Bienvenue, {prof_info['prenom']} {prof_info['nom']}")
    
   
    stats = conn.execute("""
        SELECT 
            COUNT(c.id) as total_cours,
            COALESCE(SUM(s.total_consultations), 0) as total_consultations,
            COALESCE(AVG(s.note_moyenne), 0) as note_moyenne,
            COALESCE(SUM(s.total_reviews), 0) as total_reviews
        FROM cours c
        LEFT JOIN statistiques s ON c.id = s.cours_id
        WHERE c.professeur_id = ?
    """, (prof_id,)).fetchone()
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Mes cours", stats['total_cours'])
    with col2:
        st.metric("Total vues", stats['total_consultations'])
    with col3:
        st.metric("Note moyenne", f"{stats['note_moyenne']:.1f}/5")
    with col4:
        st.metric("Total avis", stats['total_reviews'])
    
    st.markdown("---")
    
    # Charts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Mes cours les plus populaires")
        top_courses = pd.read_sql_query("""
            SELECT c.titre, s.total_consultations, m.nom as matiere
            FROM cours c
            JOIN statistiques s ON c.id = s.cours_id
            JOIN matieres m ON c.matiere_id = m.id
            WHERE c.professeur_id = ?
            ORDER BY s.total_consultations DESC
            LIMIT 5
        """, conn, params=(prof_id,))
        
        if not top_courses.empty:
            fig = px.bar(top_courses, x='total_consultations', y='titre',
                        orientation='h',
                        color='total_consultations',
                        color_continuous_scale='viridis')
            fig.update_layout(showlegend=False, height=300, yaxis={'categoryorder':'total ascending'})
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Distribution par matière")
        matiere_dist = pd.read_sql_query("""
            SELECT m.nom as matiere, COUNT(c.id) as nombre
            FROM cours c
            JOIN matieres m ON c.matiere_id = m.id
            WHERE c.professeur_id = ?
            GROUP BY m.nom
        """, conn, params=(prof_id,))
        
        if not matiere_dist.empty:
            fig = px.pie(matiere_dist, values='nombre', names='matiere',
                        color_discrete_sequence=px.colors.sequential.Viridis)
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Course list with details
    st.subheader("Mes cours")
    
    my_courses = conn.execute("""
        SELECT 
            c.id, c.titre, c.niveau, c.type_contenu,
            m.nom as matiere,
            COALESCE(s.total_consultations, 0) as consultations,
            COALESCE(s.total_likes, 0) as likes,
            COALESCE(s.note_moyenne, 0) as note,
            COALESCE(s.total_reviews, 0) as reviews,
            c.date_ajout
        FROM cours c
        JOIN matieres m ON c.matiere_id = m.id
        LEFT JOIN statistiques s ON c.id = s.cours_id
        WHERE c.professeur_id = ?
        ORDER BY c.date_ajout DESC
    """, (prof_id,)).fetchall()
    
    for cours in my_courses:
        with st.expander(f" {cours['titre']} - {cours['matiere']}", expanded=False):
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Consultations", cours['consultations'])
            with col2:
                st.metric("Likes", cours['likes'])
            with col3:
                st.metric("Note", f"{cours['note']:.1f}/5" if cours['note'] > 0 else "N/A")
            with col4:
                st.metric("Avis", cours['reviews'])
            
            # Recent reviews
            reviews = conn.execute("""
                SELECT note_etoiles, commentaire, date_review
                FROM reviews
                WHERE cours_id = ?
                ORDER BY date_review DESC
                LIMIT 3
            """, (cours['id'],)).fetchall()
            
            if reviews:
                st.markdown("**Avis récents:**")
                for review in reviews:
                    st.markdown(f"- {'⭐' * review['note_etoiles']} *{review['commentaire']}* ({review['date_review']})")
    
    conn.close()


def add_course_form(user):
    st.markdown("<h1 class='main-header'>Ajouter un nouveau cours</h1>", unsafe_allow_html=True)
    
    with st.form("add_course_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            titre = st.text_input("Titre du cours *", placeholder="Ex: Introduction à Python")
            
            matieres = get_matieres()
            matiere = st.selectbox(
                "Matière *",
                options=matieres,
                format_func=lambda x: x["nom"]
            )
            
            niveau = st.selectbox("Niveau *", ["debutant", "intermediaire", "avance"])
            
            duree = st.number_input("Durée (minutes)", min_value=1, value=60)
        
        with col2:
            type_contenu = st.selectbox("Type de contenu *", ["cours", "exercice", "projet", "video", "document"])
            
            url_externe = st.text_input("Lien externe", placeholder="https://...")
            
            mots_cles = st.text_input("Mots-clés", placeholder="python,programmation,variables")
        
        description = st.text_area("Description *", placeholder="Décrivez le contenu du cours...", height=150)
        
        submit = st.form_submit_button("Ajouter le cours", use_container_width=True)
        
        if submit:
            if not titre or not description:
                st.error("Veuillez remplir tous les champs obligatoires (*)")
            else:
                conn = get_conn()
                conn.execute("""
                    INSERT INTO cours 
                    (titre, description, matiere_id, professeur_id, niveau, type_contenu, 
                     url_externe, duree_minutes, mots_cles, date_ajout)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
                """, (titre, description, matiere["id"], user["professeur_id"], 
                      niveau, type_contenu, url_externe, duree, mots_cles))
                conn.commit()
                conn.close()
                
                st.success("Cours ajouté avec succès!")
                st.balloons()
                st.rerun()
def dashboard():
    user = st.session_state.user
    
    with st.sidebar:
        st.markdown(f"### {user['username']}")
        st.caption(f"Rôle: {user['role'].capitalize()}")
        st.markdown("---")
        
        if user["role"] == "admin":
            menu_options = ["Statistiques"]
        elif user["role"] == "professeur":
            menu_options = ["Tableau de bord", "Ajouter un cours"]
        elif user["role"] == "student":  
            menu_options = ["Catalogue"]
        else:
            menu_options = ["Catalogue"]  
        
        menu_options.append("Déconnexion")
        
        choice = st.radio("Navigation", menu_options, label_visibility="collapsed")
        
        if choice == "Déconnexion":
            st.session_state.user = None
            st.rerun()
    
    if user["role"] == "admin":
        if choice == "Statistiques":
            admin_dashboard()
        elif choice == "Gestion":
            st.info("Module de gestion en développement")
    
    elif user["role"] == "professeur":
        if choice == "Tableau de bord":
            professor_dashboard(user)
        elif choice == "Mes cours":
            professor_dashboard(user)
        elif choice == "Ajouter un cours":
            add_course_form(user)
    
    elif user["role"] == "student":  
        if choice == "Catalogue":
            student_dashboard()
        elif choice == "Mes favoris":
            st.info("Module favoris en développement")
    
    else:  
        student_dashboard()

def check_consultations():
    conn = get_conn()
    c = conn.cursor()
    
    print(" VÉRIFICATION DES CONSULTATIONS")
    
    
    total = c.execute("SELECT COUNT(*) FROM consultations").fetchone()[0]
    print(f"\n Total consultations dans la table: {total}")
    
    
    print("\n Top 10 cours par consultations:")
    top = c.execute("""
        SELECT c.titre, COUNT(cons.id) as nb_consultations
        FROM cours c
        LEFT JOIN consultations cons ON c.id = cons.cours_id
        GROUP BY c.id, c.titre
        ORDER BY nb_consultations DESC
        LIMIT 10
    """).fetchall()
    
    for i, row in enumerate(top, 1):
        print(f"   {i}. {row[0]}: {row[1]} consultations")
    
    #
    print("\n Vérification table statistiques:")
    stats_total = c.execute("""
        SELECT SUM(total_consultations) FROM statistiques
    """).fetchone()[0] or 0
    print(f"   Somme des consultations dans statistiques: {stats_total}")
    
    
    print("\n Dernières 5 consultations:")
    recent = c.execute("""
        SELECT c.titre, cons.date_consultation, cons.duree_secondes
        FROM consultations cons
        JOIN cours c ON cons.cours_id = c.id
        ORDER BY cons.date_consultation DESC
        LIMIT 5
    """).fetchall()
    
    for row in recent:
        print(f"   - {row[0]} | {row[1]} | {row[2]}s")
    
    print("="*60 + "\n")
    
    conn.close()
# main
if st.session_state.user is None:
    st.markdown("<h1 style='text-align: center; margin-bottom: 3rem;'> n7 Acad</h1>", unsafe_allow_html=True)
    check_consultations()
    t1, t2 = st.tabs(["Connexion", "Inscription"])
    with t1:
        login()
    with t2:
        register()
else:
    dashboard()