# Crazyflie 2 MuJoCo Mini Project

Mini-projet Python basé sur le modèle **Bitcraze Crazyflie 2** du dépôt Google DeepMind `mujoco_menagerie`.

Objectif : charger le modèle MJCF du drone Crazyflie 2 dans MuJoCo, lancer une petite simulation et tester un contrôleur de vol stationnaire simple.

## Source du modèle

Le modèle original vient de :

- https://github.com/google-deepmind/mujoco_menagerie/tree/main/bitcraze_crazyflie_2

Le README original indique que le modèle Crazyflie 2 est une description MJCF simplifiée, dérivée d'une description ROS publique, et qu'il nécessite MuJoCo 2.2.2 ou plus récent.

## Structure

```text
crazyflie_mujoco_mini_project/
├── README.md
├── requirements.txt
├── pyproject.toml
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── download_model.py
│   ├── simulate.py
│   └── hover_controller.py
├── models/
│   └── bitcraze_crazyflie_2/
│       └── README.md
└── .github/
    └── workflows/
        └── python-check.yml
```

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
```

## Télécharger le modèle Crazyflie 2

```bash
python -m src.download_model
```

Cette commande télécharge `cf2.xml`, `scene.xml`, `cf2.png`, `LICENSE`, `CHANGELOG.md` et les fichiers `.obj` nécessaires depuis le dépôt original.

## Lancer une simulation simple

```bash
python -m src.simulate --steps 1000
```

Mode viewer interactif, si disponible :

```bash
python -m src.simulate --viewer
```

## Idées d'amélioration

- Ajouter un vrai contrôleur PID altitude/attitude.
- Enregistrer les états du drone dans un CSV.
- Visualiser les trajectoires avec Matplotlib.
- Ajouter un environnement Gymnasium/RL.

## Licence

Ce mini-projet garde une licence MIT. Le modèle original est également publié sous licence MIT dans le dossier Crazyflie 2 du dépôt `mujoco_menagerie`.
