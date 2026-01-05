# GestionDon

Ce projet est une application Flask pour la gestion des dons.

## Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

## Installation

1. **Cloner le dépôt**

```bash
git clone <url-du-repo>
cd GestionDon
```

2. **Créer un environnement virtuel (recommandé)**

```bash
python -m venv venv
venv\Scripts\activate  # Sur Windows
# source venv/bin/activate  # Sur Linux/Mac
```

3. **Installer les dépendances**

```bash
pip install -r requirements.txt
```

> Si le fichier `requirements.txt` n'existe pas, créez-le et ajoutez-y les dépendances nécessaires (par exemple Flask).

## Lancement de l'application

```bash
python app.py
```

L'application sera accessible à l'adresse http://127.0.0.1:5000/

## Structure du projet

- `app.py` : Point d'entrée de l'application Flask
- `static/` : Fichiers statiques (CSS, JS, images)
- `templates/` : Templates HTML Jinja2

## Contribution

1. Forkez le projet
2. Créez une branche pour votre fonctionnalité (`git checkout -b feature/ma-fonctionnalite`)
3. Commitez vos modifications (`git commit -am 'Ajout d'une fonctionnalité'`)
4. Poussez la branche (`git push origin feature/ma-fonctionnalite`)
5. Ouvrez une Pull Request

## Licence

Ce projet est sous licence MIT.

