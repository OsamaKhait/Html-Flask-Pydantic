# Fondation Alia - Gestion des Fournisseurs

Application Flask simple permettant de gérer une liste de fournisseurs.  
Les données sont stockées en mémoire à l’aide de classes **Pydantic** (pas de base de données).  

## Fonctionnalités

- Affichage de la liste des fournisseurs
- Ajout d’un fournisseur via un formulaire
- Modification d’un fournisseur existant
- Suppression d’un fournisseur
- Validation des données avec **Pydantic**
- Utilisation de **Jinja2 templates** avec un layout (`base.html`) factorisant header et footer
- Fichiers statiques pour le CSS et le JavaScript

## Prérequis

- Python 3.10 ou supérieur
- pip et virtualenv recommandés

## Installation

1. Cloner le dépôt :
   ```bash
   git clone https://github.com/ton-compte/alia-suppliers.git
   cd alia-suppliers
   ```

2. Créer et activer un environnement virtuel :
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate   # macOS / Linux
   .venv\Scripts\activate      # Windows
   ```

3. Installer les dépendances :
   ```bash
   pip install -r requirements.txt
   ```

   Si nécessaire, installer le validateur d’emails :
   ```bash
   pip install email-validator
   ```

## Lancement de l’application

```bash
python app.py
```

Ouvrir ensuite dans un navigateur :  
[http://127.0.0.1:5000](http://127.0.0.1:5000)

## Structure du projet

```
alia-suppliers/
├── app.py
├── requirements.txt
├── static/
│   ├── css/
│   │   └── site.css
│   └── js/
│       └── app.js
└── templates/
    ├── base.html
    └── suppliers/
        ├── list.html
        └── form.html
```

## Technologies utilisées

- [Flask](https://flask.palletsprojects.com/)
- [Pydantic](https://docs.pydantic.dev/)
- [Bootstrap 5](https://getbootstrap.com/)

## Auteur

Projet développé dans le cadre d’un exercice avec Flask et Pydantic.
