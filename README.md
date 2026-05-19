#  Hub de détection de phishing (IA + Gmail + outil SOC)

Un projet de cybersécurité qui analyse des emails, détecte les tentatives de phishing grâce au Machine Learning et génère des rapports automatiques (PDF ou email).

---

##  Fonctionnalités

-  Connexion à un compte Gmail (OAuth)
-  Détection de phishing par IA (Machine Learning)
-  Analyse des URLs (signaux de phishing)
-  Score de risque (0 à 100)
-  Génération de rapports PDF
-  Envoi de rapports par email (bot automatique)
-  Support multi-comptes (système hub)

---

##  Modèle d’IA

Utilise :
- Vectorisation TF-IDF
- Classifieur Régression Logistique

Entraîné sur :
- emails de phishing (urgence, faux login, alertes sécurité)
- emails légitimes (réunions, factures, mises à jour)

---

##  Installation

```bash
pip install -r requirements.txt