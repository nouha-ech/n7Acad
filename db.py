import sqlite3
import random
from datetime import datetime, timedelta

DB_NAME = "db.db"

professeurs = [
    ("El Amrani", "Youssef", "y.elamrani@gmail.com", 1),
    ("Bennani", "Khadija", "k.bennani@gmail.com", 1),
    ("Alaoui", "Hassan", "h.alaoui@gmail.com", 1),
    ("Chraibi", "Fatima", "f.chraibi@gmail.com", 1),
]


users = [
    ("admin", "admin123", "admin", None),
    ("youssef", "pass123", "professeur", 1),
    ("khadija", "pass123", "professeur", 2),
    ("nouha", "pass123", "student", None),
]


matieres = [
    ('Python', 'Langage de programmation polyvalent et puissant', 0, 0, 1),
    ('JavaScript', 'Langage pour le développement web', 0, 0, 1),
    ('SQL', 'Gestion et requêtes de bases de données', 0, 0, 1),
    ('Network', 'Réseaux informatiques et protocoles', 0, 0, 1),
    ('Linux', 'Système d\'exploitation et administration', 0, 0, 1),
    ('DevOps', 'CI/CD, Docker, Kubernetes', 0, 0, 1),
    ('Cybersécurité', 'Sécurité informatique et hacking éthique', 0, 0, 1),
    ('Data Science', 'Analyse de données et machine learning', 0, 0, 1),
    ('Web Development', 'HTML, CSS, frameworks web', 0, 0, 1),
    ('Git & GitHub', 'Gestion de versions et collaboration', 0, 0, 1),
]
cours_data = [
    # PYTHON
    ('Python pour Débutants', 'Introduction complète à Python', 1,1, 'debutant', 'cours', '/files/python_intro.pdf', 'python_intro.pdf', 2100000, None, 120, 'variables,fonctions,boucles,conditions'),
    ('Python Avancé - POO', 'Programmation orientée objet en Python', 1,1, 'avance', 'cours', '/files/python_poo.pdf', 'python_poo.pdf', 3500000, None, 180, 'classes,objets,héritage,polymorphisme'),
    ('Data Structures en Python', 'Listes, dictionnaires, sets, tuples', 1,1, 'intermediaire', 'cours', '/files/python_structures.pdf', 'python_structures.pdf', 2800000, None, 150, 'listes,dictionnaires,structures'),
    ('Python - Manipulation de Fichiers', 'Lire et écrire des fichiers', 1,1, 'intermediaire', 'cours', '/files/python_files.pdf', 'python_files.pdf', 1900000, None, 90, 'fichiers,CSV,JSON,serialization'),
    ('Exercices Python - Variables', 'Série d\'exercices pratiques', 1,1, 'debutant', 'exercice', '/files/python_exo1.pdf', 'python_exo1.pdf', 980000, None, 60, 'exercices,pratique,variables'),
    ('Projet Python - Calculatrice', 'Créer une calculatrice complète', 1,1, 'intermediaire', 'projet', '/files/python_calc.pdf', 'python_calc.pdf', 1200000, None, 120, 'projet,calculatrice,GUI'),
    ('Python - Web Scraping', 'BeautifulSoup et Selenium', 1,1, 'avance', 'cours', '/files/python_scraping.pdf', 'python_scraping.pdf', 3200000, None, 160, 'web scraping,BeautifulSoup,Selenium'),
    ('Python - APIs REST', 'Créer et consommer des APIs', 1,1, 'avance', 'cours', '/files/python_api.pdf', 'python_api.pdf', 2900000, None, 140, 'API,REST,Flask,requests'),
    ('JavaScript Fondamentaux', 'Bases du langage JavaScript', 2,1, 'debutant', 'cours', '/files/js_intro.pdf', 'js_intro.pdf', 2300000, None, 110, 'JavaScript,variables,fonctions,DOM'),
    ('JavaScript ES6+', 'Fonctionnalités modernes de JS', 2,1, 'intermediaire', 'cours', '/files/js_es6.pdf', 'js_es6.pdf', 2700000, None, 130, 'ES6,arrow functions,promises,async'),
    ('JavaScript - DOM Manipulation', 'Interagir avec le DOM', 2,1, 'intermediaire', 'cours', '/files/js_dom.pdf', 'js_dom.pdf', 2100000, None, 100, 'DOM,manipulation,événements'),
    ('JavaScript Async/Await', 'Programmation asynchrone', 2, 1,'avance', 'cours', '/files/js_async.pdf', 'js_async.pdf', 2500000, None, 120, 'async,await,promises,callbacks'),
    ('React.js Introduction', 'Créer des interfaces avec React', 2,1, 'intermediaire', 'cours', '/files/react_intro.pdf', 'react_intro.pdf', 3400000, None, 170, 'React,components,hooks,JSX'),
    ('Node.js Backend', 'Développement backend avec Node', 2,1, 'avance', 'cours', '/files/nodejs.pdf', 'nodejs.pdf', 3800000, None, 190, 'Node.js,Express,backend,API'),
    ('Projet JS - Todo App', 'Application de gestion de tâches', 2,1, 'intermediaire', 'projet', '/files/js_todo.pdf', 'js_todo.pdf', 1500000, None, 150, 'projet,todo,localStorage'),
    ('TypeScript Essentials', 'JavaScript typé pour plus de robustesse', 2,1, 'avance', 'cours', '/files/typescript.pdf', 'typescript.pdf', 3100000, None, 150, 'TypeScript,types,interfaces,generics'),

    # SQL
    ('SQL pour Débutants', 'Introduction aux bases de données', 3,2, 'debutant', 'cours', '/files/sql_intro.pdf', 'sql_intro.pdf', 2400000, None, 120, 'SQL,SELECT,WHERE,JOIN'),
    ('SQL Avancé - Jointures', 'INNER, LEFT, RIGHT, FULL JOIN', 3,2, 'intermediaire', 'cours', '/files/sql_joins.pdf', 'sql_joins.pdf', 2800000, None, 140, 'JOIN,INNER,LEFT,RIGHT,FULL'),
    ('SQL - Fonctions et Agrégations', 'COUNT, SUM, AVG, GROUP BY', 3,2, 'intermediaire', 'cours', '/files/sql_functions.pdf', 'sql_functions.pdf', 2200000, None, 110, 'fonctions,COUNT,SUM,AVG,GROUP BY'),
    ('Design de Bases de Données', 'Modélisation et normalisation', 3, 2,'intermediaire', 'cours', '/files/db_design.pdf', 'db_design.pdf', 3100000, None, 160, 'modélisation,normalisation,MCD,MLD'),
    ('SQL - Procédures Stockées', 'Créer des procédures et triggers', 3,2, 'avance', 'cours', '/files/sql_procedures.pdf', 'sql_procedures.pdf', 2900000, None, 150, 'procédures,triggers,fonctions'),
    ('PostgreSQL Administration', 'Administrer une base PostgreSQL', 3, 2,'avance', 'cours', '/files/postgresql.pdf', 'postgresql.pdf', 3400000, None, 170, 'PostgreSQL,admin,backup,restore'),
    ('Exercices SQL - Requêtes', 'Pratique des requêtes SQL', 3,2, 'intermediaire', 'exercice', '/files/sql_exo.pdf', 'sql_exo.pdf', 1100000, None, 90, 'exercices,requêtes,pratique'),
    ('NoSQL - MongoDB', 'Introduction aux bases NoSQL', 3,2, 'intermediaire', 'cours', '/files/mongodb.pdf', 'mongodb.pdf', 2700000, None, 130, 'MongoDB,NoSQL,documents,collections'),

    # NETWORK
    ('Réseaux - Introduction', 'Bases des réseaux informatiques', 4,2, 'debutant', 'cours', '/files/network_intro.pdf', 'network_intro.pdf', 2600000, None, 130, 'réseaux,IP,TCP,UDP,OSI'),
    ('Modèle OSI et TCP/IP', 'Les 7 couches du modèle OSI', 4,2, 'intermediaire', 'cours', '/files/osi_model.pdf', 'osi_model.pdf', 2900000, None, 140, 'OSI,TCP/IP,protocoles,couches'),
    ('Adressage IP et Subnetting', 'IPv4, IPv6, calcul de sous-réseaux', 4,2, 'intermediaire', 'cours', '/files/ip_subnetting.pdf', 'ip_subnetting.pdf', 2400000, None, 120, 'IP,IPv4,IPv6,subnetting,CIDR'),
    ('Routage et Switching', 'Protocoles de routage (RIP, OSPF)', 4,2, 'avance', 'cours', '/files/routing.pdf', 'routing.pdf', 3300000, None, 170, 'routage,RIP,OSPF,BGP,VLAN'),
    ('Protocoles Réseau', 'HTTP, HTTPS, FTP, SSH, DNS', 4,2, 'intermediaire', 'cours', '/files/protocols.pdf', 'protocols.pdf', 2700000, None, 140, 'HTTP,HTTPS,FTP,SSH,DNS,DHCP'),
    ('Sécurité Réseau', 'Firewall, VPN, IDS/IPS', 4,2, 'avance', 'cours', '/files/network_security.pdf', 'network_security.pdf', 3500000, None, 180, 'firewall,VPN,IDS,IPS,sécurité'),
    ('Wireshark - Analyse de Paquets', 'Capturer et analyser le trafic réseau', 4,2, 'avance', 'cours', '/files/wireshark.pdf', 'wireshark.pdf', 2800000, None, 150, 'Wireshark,analyse,paquets,capture'),
    ('Configuration Cisco - Basics', 'Configuration de base des routeurs', 4,2, 'intermediaire', 'cours', '/files/cisco_basics.pdf', 'cisco_basics.pdf', 2500000, None, 130, 'Cisco,routeurs,configuration,CLI'),

    # LINUX
    ('Linux pour Débutants', 'Introduction au système Linux', 5,3, 'debutant', 'cours', '/files/linux_intro.pdf', 'linux_intro.pdf', 2300000, None, 120, 'Linux,commandes,terminal,shell'),
    ('Commandes Linux Essentielles', 'ls, cd, cp, mv, rm, grep', 5,3, 'debutant', 'cours', '/files/linux_commands.pdf', 'linux_commands.pdf', 2100000, None, 110, 'commandes,terminal,bash,shell'),
    ('Bash Scripting', 'Automatiser avec des scripts bash', 5,3, 'intermediaire', 'cours', '/files/bash_scripting.pdf', 'bash_scripting.pdf', 2800000, None, 150, 'bash,scripting,automatisation,scripts'),
    ('Administration Linux', 'Gestion des utilisateurs et permissions', 5,3, 'intermediaire', 'cours', '/files/linux_admin.pdf', 'linux_admin.pdf', 3200000, None, 170, 'administration,users,permissions,sudo'),
    ('Linux - Gestion des Packages', 'apt, yum, dnf, package managers', 5,3, 'intermediaire', 'cours', '/files/linux_packages.pdf', 'linux_packages.pdf', 2400000, None, 120, 'packages,apt,yum,installation'),
    ('Linux - Services et Systemd', 'Gérer les services système', 5, 3,'avance', 'cours', '/files/systemd.pdf', 'systemd.pdf', 2900000, None, 140, 'systemd,services,daemon,systemctl'),
    ('Configuration Serveur Web Linux', 'Apache et Nginx sur Linux', 5,3, 'avance', 'cours', '/files/linux_webserver.pdf', 'linux_webserver.pdf', 3400000, None, 180, 'Apache,Nginx,serveur web,configuration'),
    ('Linux - Surveillance et Logs', 'top, htop, journalctl, logs', 5, 3,'avance', 'cours', '/files/linux_monitoring.pdf', 'linux_monitoring.pdf', 2600000, None, 130, 'monitoring,logs,top,htop,journalctl'),

    ('Cybersécurité pour Débutants', 'Bases de la sécurité informatique', 7,3, 'debutant', 'cours', '/files/cyber_intro.pdf', 'cyber_intro.pdf', 2200000, None, 110, 'cybersécurité,virus,firewall,menaces'),
    ('Cryptographie', 'Chiffrement symétrique et asymétrique', 7,3, 'intermediaire', 'cours', '/files/cryptography.pdf', 'cryptography.pdf', 2700000, None, 140, 'cryptographie,crypto,symétrique,asymétrique'),
    ('Sécurité Réseau', 'Firewall, VPN, IDS/IPS', 7,3, 'intermediaire', 'cours', '/files/network_security2.pdf', 'network_security2.pdf', 2500000, None, 130, 'réseau,firewall,VPN,IDS,IPS'),
    ('Tests d\'Intrusion', 'Techniques et outils de pentesting', 7,3, 'avance', 'cours', '/files/pentesting.pdf', 'pentesting.pdf', 3000000, None, 160, 'pentesting,tests d\'intrusion,ethical hacking'),
    ('Sécurité Web', 'OWASP, vulnérabilités web', 7,3, 'avance', 'cours', '/files/web_security.pdf', 'web_security.pdf', 3200000, None, 170, 'OWASP,XSS,SQLi,web security'),
    ('Sécurité des Applications', 'Meilleures pratiques de sécurité', 7,3, 'intermediaire', 'cours', '/files/app_security.pdf', 'app_security.pdf', 2800000, None, 150, 'sécurité,applications,pratiques,devsecops'),
    ('Analyse de Malware', 'Identifier et analyser les malwares', 7,3, 'avance', 'cours', '/files/malware_analysis.pdf', 'malware_analysis.pdf', 3100000, None, 160, 'malware,analyse,virus,cybersecurity'),
    ('Projet Cybersecurity', 'Mise en pratique de la sécurité', 7, 3,'avance', 'projet', '/files/cyber_project.pdf', 'cyber_project.pdf', 3300000, None, 180, 'projet,sécurité,pratique,cyber'),

    ('Introduction à la Data Science', 'Bases de la science des données', 8,4, 'debutant', 'cours', '/files/datascience_intro.pdf', 'datascience_intro.pdf', 2200000, None, 120, 'Data Science,Python,pandas,numpy'),
    ('Manipulation de Données avec Pandas', 'Nettoyage et analyse de données', 8,4, 'intermediaire', 'cours', '/files/pandas.pdf', 'pandas.pdf', 2600000, None, 140, 'pandas,dataframes,manipulation'),
    ('Visualisation de Données', 'Matplotlib, Seaborn', 8,4, 'intermediaire', 'cours', '/files/visualization.pdf', 'visualization.pdf', 2400000, None, 130, 'visualisation,matplotlib,seaborn,charts'),
    ('Statistiques pour Data Science', 'Concepts statistiques essentiels', 8,4, 'intermediaire', 'cours', '/files/statistics.pdf', 'statistics.pdf', 2500000, None, 140, 'statistiques,moyenne,variance,probabilités'),
    ('Machine Learning - Introduction', 'Supervisé et non supervisé', 8,4, 'avance', 'cours', '/files/ml_intro.pdf', 'ml_intro.pdf', 3000000, None, 160, 'ML,supervisé,non supervisé,algorithmes'),
    ('Regression et Classification', 'Techniques de base en ML', 8,4, 'avance', 'cours', '/files/regression_classification.pdf', 'regression_classification.pdf', 3200000, None, 170, 'regression,classification,ML,scikit-learn'),
    ('Projet Data Science', 'Analyse complète de dataset', 8,4, 'avance', 'projet', '/files/ds_project.pdf', 'ds_project.pdf', 3300000, None, 180, 'projet,dataset,analyse,ML'),
    ('Deep Learning avec TensorFlow', 'Réseaux de neurones et TensorFlow', 8,4, 'avance', 'cours', '/files/deep_learning.pdf', 'deep_learning.pdf', 3500000, None, 180, 'Deep Learning,TensorFlow,neural networks'),

    ('HTML & CSS pour Débutants', 'Bases du développement web', 9,4, 'debutant', 'cours', '/files/html_css.pdf', 'html_css.pdf', 2100000, None, 120, 'HTML,CSS,web,frontend'),
    ('JavaScript pour le Web', 'Interaction et DOM', 9,4, 'intermediaire', 'cours', '/files/js_web.pdf', 'js_web.pdf', 2500000, None, 140, 'JavaScript,DOM,frontend,web'),
    ('Bootstrap & Responsive Design', 'Créer des sites responsives', 9,4, 'intermediaire', 'cours', '/files/bootstrap.pdf', 'bootstrap.pdf', 2300000, None, 130, 'Bootstrap,responsive,frontend,design'),
    ('Projet Web - Portfolio', 'Créer un portfolio complet', 9,4, 'intermediaire', 'projet', '/files/web_portfolio.pdf', 'web_portfolio.pdf', 1800000, None, 150, 'projet,portfolio,HTML,CSS,JS'),
    ('React.js pour Web', 'Interfaces modernes avec React', 9,4, 'avance', 'cours', '/files/react_web.pdf', 'react_web.pdf', 3000000, None, 160, 'React,JSX,components,frontend'),
    ('Node.js & Express', 'Serveur backend pour web', 9,4, 'avance', 'cours', '/files/node_web.pdf', 'node_web.pdf', 3200000, None, 170, 'Node.js,Express,backend,API'),
    ('Fullstack Project', 'Développement web complet', 9,4, 'avance', 'projet', '/files/fullstack_project.pdf', 'fullstack_project.pdf', 3500000, None, 180, 'Fullstack,frontend,backend,projet'),
    ('API REST avec Node.js', 'Créer et consommer des APIs', 9,4, 'intermediaire', 'cours', '/files/api_web.pdf', 'api_web.pdf', 2700000, None, 140, 'API,REST,Node.js,Express'),


    ('Introduction à Git', 'Bases du contrôle de version', 10,4, 'debutant', 'cours', '/files/git_intro.pdf', 'git_intro.pdf', 2000000, None, 100, 'Git,version,controle,repository'),
    ('Commandes Git Essentielles', 'add, commit, push, pull', 10,4, 'debutant', 'cours', '/files/git_commands.pdf', 'git_commands.pdf', 2100000, None, 110, 'Git,commit,push,pull,branch'),
    ('Branches et Merges', 'Gérer des branches avec Git', 10, 4,'intermediaire', 'cours', '/files/git_branch.pdf', 'git_branch.pdf', 2300000, None, 130, 'branches,merge,Git,workflow'),
    ('GitHub Basics', 'Déposer et gérer des repos sur GitHub', 10, 4,'intermediaire', 'cours', '/files/github_intro.pdf', 'github_intro.pdf', 2400000, None, 140, 'GitHub,repo,remote,collaboration'),
    ('Collaborer avec GitHub', 'Pull requests et workflow collaboratif', 10,4, 'intermediaire', 'cours', '/files/github_collab.pdf', 'github_collab.pdf', 2500000, None, 150, 'GitHub,PR,collaboration,workflow'),
    ('Git Avancé', 'Rebase, cherry-pick, stash', 10,4, 'avance', 'cours', '/files/git_advanced.pdf', 'git_advanced.pdf', 2600000, None, 160, 'Git,rebase,cherry-pick,stash'),
    ('Projet Git & GitHub', 'Travailler sur un projet collaboratif', 10, 4,'avance', 'projet', '/files/git_project.pdf', 'git_project.pdf', 2700000, None, 170, 'projet,GitHub,collaboration,workflow'),
    ('Git Hooks & Automation', 'Automatiser les workflows Git', 10,4, 'avance', 'cours', '/files/git_hooks.pdf', 'git_hooks.pdf', 2800000, None, 150, 'Git,hooks,automation,workflow'),

    ]

def get_conn():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    conn = get_conn()
    c = conn.cursor()

    c.executescript("""
    CREATE TABLE professeurs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT NOT NULL,
        prenom TEXT NOT NULL,
        email TEXT UNIQUE,
        actif INTEGER DEFAULT 1
    );

    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT CHECK(role IN ('admin','professeur','student')) NOT NULL,
        professeur_id INTEGER,
        FOREIGN KEY (professeur_id) REFERENCES professeurs(id)
    );

    CREATE TABLE matieres (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nom TEXT UNIQUE NOT NULL,
        description TEXT,
        nombre_cours INTEGER DEFAULT 0,
        total_consultations INTEGER DEFAULT 0,
        actif INTEGER DEFAULT 1
    );

    CREATE TABLE cours (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titre TEXT NOT NULL,
        description TEXT,
        matiere_id INTEGER NOT NULL,
        professeur_id INTEGER NOT NULL,
        niveau TEXT,
        type_contenu TEXT,
        fichier_path TEXT,
        fichier_nom TEXT,
        fichier_taille INTEGER,
        url_externe TEXT,
        duree_minutes INTEGER,
        date_ajout DATETIME DEFAULT CURRENT_TIMESTAMP,
        mots_cles TEXT,
        FOREIGN KEY (matiere_id) REFERENCES matieres(id),
        FOREIGN KEY (professeur_id) REFERENCES professeurs(id)
    );

    CREATE TABLE consultations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cours_id INTEGER,
        date_consultation DATETIME,
        duree_secondes INTEGER,
        FOREIGN KEY (cours_id) REFERENCES cours(id)
    );

    CREATE TABLE likes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cours_id INTEGER,
        date_like DATETIME,
        FOREIGN KEY (cours_id) REFERENCES cours(id)
    );

    CREATE TABLE reviews (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cours_id INTEGER,
        note_etoiles INTEGER,
        commentaire TEXT,
        date_review DATETIME,
        utile_count INTEGER,
        FOREIGN KEY (cours_id) REFERENCES cours(id)
    );

    CREATE TABLE statistiques (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cours_id INTEGER UNIQUE,
        total_consultations INTEGER,
        total_likes INTEGER,
        total_reviews INTEGER,
        note_moyenne REAL,
        duree_moyenne_minutes REAL,
        popularite_score REAL,
        FOREIGN KEY (cours_id) REFERENCES cours(id)
    );
    """)


    c.executemany(
    "INSERT INTO professeurs (nom, prenom, email, actif) VALUES (?, ?, ?, ?)",
    professeurs
)

    for u in users:
        c.execute(
        "INSERT INTO users (username,password,role,professeur_id) VALUES (?,?,?,?)",
        (u[0], u[1], u[2], u[3]) 
    )

    c.executemany(
        "INSERT INTO matieres (nom, description, nombre_cours, total_consultations, actif) VALUES (?,?,?,?,?)",
        matieres
    )


    c.executemany("""
        INSERT INTO cours
        (titre, description, matiere_id, professeur_id, niveau, type_contenu,
         fichier_path, fichier_nom, fichier_taille, url_externe, duree_minutes, mots_cles)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, cours_data)

    conn.commit()
    conn.close()
    print(" Database initialized successfully")

def insert_interactions():
    conn = get_conn()
    c = conn.cursor()

    c.execute("SELECT id FROM cours")
    cours_ids = [row["id"] for row in c.fetchall()]

    start_date = datetime.now() - timedelta(days=30)

    consultations = [
        (random.choice(cours_ids),
         (start_date + timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d %H:%M:%S"),
         random.randint(300, 4000))
        for _ in range(200)
    ]

    likes = [
        (random.choice(cours_ids),
         (start_date + timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d %H:%M:%S"))
        for _ in range(100)
    ]

    reviews = [
        (random.choice(cours_ids),
         random.randint(1, 5),
         f"Commentaire {i}",
         (start_date + timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d %H:%M:%S"),
         random.randint(0, 10))
        for i in range(50)
    ]

    c.executemany("INSERT INTO consultations (cours_id,date_consultation,duree_secondes) VALUES (?,?,?)", consultations)
    c.executemany("INSERT INTO likes (cours_id,date_like) VALUES (?,?)", likes)
    c.executemany("INSERT INTO reviews (cours_id,note_etoiles,commentaire,date_review,utile_count) VALUES (?,?,?,?,?)", reviews)

    conn.commit()
    conn.close()
    print(" Interactions inserted")

def create_stats():
    conn = get_conn()
    c = conn.cursor()

    c.execute("DELETE FROM statistiques")

    c.execute("""
        INSERT INTO statistiques
        (cours_id, total_consultations, total_likes, total_reviews,
         note_moyenne, duree_moyenne_minutes, popularite_score)
        SELECT
            c.id,
            COALESCE(COUNT(DISTINCT cons.id), 0),
            COALESCE((SELECT COUNT(*) FROM likes l WHERE l.cours_id = c.id), 0),
            COALESCE((SELECT COUNT(*) FROM reviews r WHERE r.cours_id = c.id), 0),
            (SELECT AVG(note_etoiles) FROM reviews r WHERE r.cours_id = c.id),
            COALESCE(AVG(cons.duree_secondes)/60, 0),
            COALESCE(COUNT(DISTINCT cons.id), 0) * 1.0
        FROM cours c
        LEFT JOIN consultations cons ON cons.cours_id = c.id
        GROUP BY c.id
    """)

    conn.commit()
    conn.close()
    print(" Statistics created")

def get_user(username):
    """Get user by username"""
    conn = get_conn()
    user = conn.execute(
        "SELECT * FROM users WHERE username = ?", 
        (username,)
    ).fetchone()
    conn.close()
    return user


def create_user(username, password, role, professeur_id=None):
    """Create a new user"""
    conn = get_conn()
    try:
        conn.execute(
            "INSERT INTO users (username, password, role, professeur_id) VALUES (?, ?, ?, ?)",
            (username, password, role, professeur_id) 
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def get_matieres():
    """Get all active matieres"""
    conn = get_conn()
    matieres = conn.execute(
        "SELECT * FROM matieres WHERE actif = 1 ORDER BY nom"
    ).fetchall()
    conn.close()
    return [dict(m) for m in matieres]


def get_matiere_by_id(matiere_id):
    """Get matiere by ID"""
    conn = get_conn()
    matiere = conn.execute(
        "SELECT * FROM matieres WHERE id = ?",
        (matiere_id,)
    ).fetchone()
    conn.close()
    return dict(matiere) if matiere else None

def get_cours():
    """Get all cours with related information"""
    conn = get_conn()
    cours = conn.execute("""
        SELECT 
            c.*,
            m.nom as matiere,
            p.nom || ' ' || p.prenom as professeur
        FROM cours c
        JOIN matieres m ON c.matiere_id = m.id
        JOIN professeurs p ON c.professeur_id = p.id
        ORDER BY c.date_ajout DESC
    """).fetchall()
    conn.close()
    return [dict(c) for c in cours]


def get_cours_by_matiere(matiere_id):
    """Get cours by matiere"""
    conn = get_conn()
    cours = conn.execute("""
        SELECT 
            c.*,
            m.nom as matiere,
            p.nom || ' ' || p.prenom as professeur
        FROM cours c
        JOIN matieres m ON c.matiere_id = m.id
        JOIN professeurs p ON c.professeur_id = p.id
        WHERE c.matiere_id = ?
        ORDER BY c.date_ajout DESC
    """, (matiere_id,)).fetchall()
    conn.close()
    return [dict(c) for c in cours]


def get_cours_by_professeur(professeur_id):
    """Get cours by professeur"""
    conn = get_conn()
    cours = conn.execute("""
        SELECT 
            c.*,
            m.nom as matiere,
            COALESCE(s.total_consultations, 0) as consultations,
            COALESCE(s.total_likes, 0) as likes,
            COALESCE(s.note_moyenne, 0) as note_moyenne,
            COALESCE(s.total_reviews, 0) as total_reviews
        FROM cours c
        JOIN matieres m ON c.matiere_id = m.id
        LEFT JOIN statistiques s ON c.id = s.cours_id
        WHERE c.professeur_id = ?
        ORDER BY c.date_ajout DESC
    """, (professeur_id,)).fetchall()
    conn.close()
    return [dict(c) for c in cours]


def add_cours(titre, description, matiere_id, professeur_id, niveau, type_contenu, url_externe, duree_minutes=None, mots_cles=None):
    """Add a new cours"""
    conn = get_conn()
    try:
        conn.execute("""
            INSERT INTO cours 
            (titre, description, matiere_id, professeur_id, niveau, type_contenu, 
             url_externe, duree_minutes, mots_cles, date_ajout)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
        """, (titre, description, matiere_id, professeur_id, niveau, type_contenu, 
              url_externe, duree_minutes, mots_cles))
        conn.commit()
        return True
    except Exception as e:
        print(f"Error adding cours: {e}")
        return False
    finally:
        conn.close()

def get_cours_stats(cours_id):
    """Get statistics for a specific cours"""
    conn = get_conn()
    stats = conn.execute(
        "SELECT * FROM statistiques WHERE cours_id = ?",
        (cours_id,)
    ).fetchone()
    conn.close()
    return dict(stats) if stats else None


def record_consultation(cours_id, duree_secondes=300):
    """Record a course consultation"""
    conn = get_conn()
    try:
        conn.execute("""
            INSERT INTO consultations (cours_id, date_consultation, duree_secondes)
            VALUES (?, datetime('now'), ?)
        """, (cours_id, duree_secondes))
        conn.commit()
        
        
        update_statistics(cours_id)
        return True
    except Exception as e:
        print(f"Error recording consultation: {e}")
        return False
    finally:
        conn.close()


def add_like(cours_id):
    """Add a like to a cours"""
    conn = get_conn()
    try:
        conn.execute("""
            INSERT INTO likes (cours_id, date_like)
            VALUES (?, datetime('now'))
        """, (cours_id,))
        conn.commit()
        
        
        update_statistics(cours_id)
        return True
    except Exception as e:
        print(f"Error adding like: {e}")
        return False
    finally:
        conn.close()


def add_review(cours_id, note_etoiles, commentaire):
    """Add a review to a cours"""
    conn = get_conn()
    try:
        conn.execute("""
            INSERT INTO reviews (cours_id, note_etoiles, commentaire, date_review, utile_count)
            VALUES (?, ?, ?, datetime('now'), 0)
        """, (cours_id, note_etoiles, commentaire))
        conn.commit()
        
        
        update_statistics(cours_id)
        return True
    except Exception as e:
        print(f"Error adding review: {e}")
        return False
    finally:
        conn.close()


def update_statistics(cours_id):
    """Update statistics for a specific cours"""
    conn = get_conn()
    try:
        existing = conn.execute(
            "SELECT id FROM statistiques WHERE cours_id = ?",
            (cours_id,)
        ).fetchone()
        
        if existing:
            
            conn.execute("""
                UPDATE statistiques SET
                    total_consultations = (SELECT COUNT(*) FROM consultations WHERE cours_id = ?),
                    total_likes = (SELECT COUNT(*) FROM likes WHERE cours_id = ?),
                    total_reviews = (SELECT COUNT(*) FROM reviews WHERE cours_id = ?),
                    note_moyenne = (SELECT AVG(note_etoiles) FROM reviews WHERE cours_id = ?),
                    duree_moyenne_minutes = (SELECT AVG(duree_secondes)/60 FROM consultations WHERE cours_id = ?)
                WHERE cours_id = ?
            """, (cours_id, cours_id, cours_id, cours_id, cours_id, cours_id))
        else:
            
            conn.execute("""
                INSERT INTO statistiques 
                (cours_id, total_consultations, total_likes, total_reviews, note_moyenne, duree_moyenne_minutes)
                SELECT 
                    ?,
                    (SELECT COUNT(*) FROM consultations WHERE cours_id = ?),
                    (SELECT COUNT(*) FROM likes WHERE cours_id = ?),
                    (SELECT COUNT(*) FROM reviews WHERE cours_id = ?),
                    (SELECT AVG(note_etoiles) FROM reviews WHERE cours_id = ?),
                    (SELECT AVG(duree_secondes)/60 FROM consultations WHERE cours_id = ?)
            """, (cours_id, cours_id, cours_id, cours_id, cours_id, cours_id))
        
        conn.commit()
    except Exception as e:
        print(f"Error updating statistics: {e}")
    finally:
        conn.close()

def check_data():
    """Verify database content"""
    conn = get_conn()
    c = conn.cursor()
    
    print("\n📊DATABASE STATUS:")
    print("=" * 50)
    
    cours_count = c.execute("SELECT COUNT(*) FROM cours").fetchone()[0]
    print(f" Cours: {cours_count}")
    
    consultations_count = c.execute("SELECT COUNT(*) FROM consultations").fetchone()[0]
    print(f"  Consultations: {consultations_count}")
    
    likes_count = c.execute("SELECT COUNT(*) FROM likes").fetchone()[0]
    print(f"  Likes: {likes_count}")
    
    reviews_count = c.execute("SELECT COUNT(*) FROM reviews").fetchone()[0]
    print(f" Reviews: {reviews_count}")
    
    stats_count = c.execute("SELECT COUNT(*) FROM statistiques").fetchone()[0]
    print(f" Statistics: {stats_count}")
    
    print("=" * 50)

    print("\nTOP 5 COURS (Consultations):")
    top_cours = c.execute("""
        SELECT c.titre, s.total_consultations, s.note_moyenne
        FROM cours c
        JOIN statistiques s ON c.id = s.cours_id
        ORDER BY s.total_consultations DESC
        LIMIT 5
    """).fetchall()
    
    for i, row in enumerate(top_cours, 1):
        note = f"{row[2]:.1f}" if row[2] is not None else "0.0"
        print(f"   {i}. {row[0]}: {row[1]} consultations (Note: {note}/5)")
    
    conn.close()

def get_global_stats():
    """Get global platform statistics"""
    conn = get_conn()
    c = conn.cursor()
    
    stats = {
        'total_cours': c.execute("SELECT COUNT(*) FROM cours").fetchone()[0],
        'total_consultations': c.execute("SELECT COUNT(*) FROM consultations").fetchone()[0],
        'total_students': c.execute("SELECT COUNT(*) FROM users WHERE role = 'student'").fetchone()[0],
        'total_professeurs': c.execute("SELECT COUNT(*) FROM professeurs WHERE actif = 1").fetchone()[0],
        'total_likes': c.execute("SELECT COUNT(*) FROM likes").fetchone()[0],
        'total_reviews': c.execute("SELECT COUNT(*) FROM reviews").fetchone()[0],
    }
    
    conn.close()
    return stats
# main

if __name__ == "__main__":
    init_db()
    insert_interactions()
    create_stats()
    check_data()