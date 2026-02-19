# Gestion et Analyse des Ressources Éducatives

Python • Streamlit • SQLite • Pandas • Plotly

---

## Description

cette application propose une solution légère, accessible et interactive développée entièrement en Python. L’interface est réalisée avec **Streamlit**, les données sont stockées dans une base relationnelle locale via **SQLite**, les traitements analytiques sont effectués avec **Pandas**, et les visualisations interactives sont générées grâce à **Plotly**.

L’application comporte **trois interfaces distinctes** :

* Interface Étudiant
* Interface Professeur
* Interface Administrateur

---

# Objectifs du Système

* Structurer et centraliser les ressources pédagogiques
* Suivre l’engagement des utilisateurs
* Fournir des indicateurs analytiques clairs
* Proposer une solution simple, légère et facilement déployable

---

# Fonctionnalités Principales

## 1. Gestion des Données Pédagogiques

L’application permet :

* L’ajout de ressources (cours, PDF, vidéos, documents)
* La modification et suppression de contenus
* L’organisation des ressources dans une base relationnelle
* Une structure évolutive facilitant l’extension future

Les données sont stockées de manière cohérente, permettant :

* Consultation rapide
* Mise à jour simplifiée
* Intégration de nouvelles fonctionnalités sans restructuration complexe

---

## 2. Suivi de l’Engagement des Utilisateurs

Le système intègre des indicateurs d’usage permettant de mesurer l’interaction avec les ressources :

* Nombre de vues
* Nombre de téléchargements
* Temps passé sur les ressources
* Fréquence d’accès par utilisateur

Ces indicateurs permettent :

* D’évaluer l’implication des étudiants
* D’identifier les ressources les plus utilisées
* De détecter les contenus peu consultés
* D’orienter les décisions pédagogiques

---

## 3. Visualisation et Tableaux de Bord

L’application propose des tableaux de bord interactifs avec :

* Graphiques dynamiques
* Statistiques synthétiques
* Indicateurs clés de performance (KPI)
* Visualisations comparatives

Les graphiques sont générés avec Plotly, offrant :

* Interactivité (zoom, filtres, survol)
* Lecture intuitive
* Accessibilité pour utilisateurs non techniques

Exemples de visualisations :

* Nombre de vues par ressource
* Engagement par étudiant
* Répartition des téléchargements
* Évolution mensuelle d’utilisation

---

## 4. Interface Administrateur
L’administrateur peut :

* Gérer les utilisateurs (étudiants et professeurs)
* Ajouter, modifier ou supprimer des ressources
* Consulter les statistiques globales
* Accéder aux tableaux de bord analytiques
* Superviser l’activité générale du système

---

## 5. Interface Professeur

Le professeur peut :

* Publier des ressources pédagogiques
* Suivre l’engagement des étudiants
* Consulter les statistiques de ses cours
* Identifier les contenus les plus consultés

---

## 6. Interface Étudiant

L’étudiant peut :

* Consulter les ressources disponibles
* Télécharger des documents
* Visualiser son historique d’activité
* Accéder à ses statistiques personnelles

---

# Architecture des Données

La base SQLite contient des tables relationnelles organisées pour :

* Utilisateurs (Admin, Professeurs, Étudiants)
* Ressources pédagogiques
* Historique d’accès
* Données d’engagement (vues, téléchargements, temps)

Cette organisation garantit :

* Cohérence des données
* Simplicité des requêtes
* Facilité d’analyse via Pandas

---

# Technologies Utilisées

| Technologie  | Rôle                                 |
| ------------ | ------------------------------------ |
| Python 3.10+ | Langage principal                    |
| Streamlit    | Interface web interactive            |
| SQLite       | Base de données relationnelle locale |
| Pandas       | Analyse et manipulation de données   |
| Plotly       | Visualisation interactive            |

---

# Installation

## 1. Cloner le projet

```bash
git clone https://github.com/nouha-ech/n7Acad.git
cd gestion-ressources
```

## 2. Créer un environnement virtuel

```bash
python -m venv venv
```

Activation :

Windows :

```bash
venv\Scripts\activate
```

Linux / Mac :

```bash
source venv/bin/activate
```

## 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

## 4. Lancer l’application

```bash
streamlit run app.py
```

# Accessibilité et Simplicité

L’application se distingue par :

* Aucune infrastructure complexe requise
* Base locale légère (SQLite)
* Déploiement simple
* Prise en main rapide
* Adaptée à un environnement académique

Elle ne nécessite ni serveur dédié ni configuration avancée, ce qui facilite son adoption et son utilisation.

---

# Conclusion

Cette application constitue une solution complète pour :

* Centraliser les ressources éducatives
* Mesurer l’engagement des étudiants
* Visualiser les données pédagogiques
* Aider à la prise de décision

Elle démontre l’efficacité d’une architecture légère combinant Streamlit, SQLite, Pandas et Plotly pour construire un système d’analyse éducative interactif et évolutif.
