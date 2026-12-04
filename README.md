# TaskBoard v0.1

TaskBoard est une API FastAPI de gestion de tâches. Les données sont stockées en mémoire et disparaissent au redémarrage. Lancez une seule instance pour ce TP.

## Prérequis

Python 3.11 ou plus récent et Git.

## Installation sous Windows (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Sous macOS ou Linux, utilisez `.venv/bin/python` et `cp .env.example .env`.

## Démarrage

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Swagger UI est disponible à l’adresse http://127.0.0.1:8000/docs. Le point de contrôle `GET /health` renvoie `{"status":"ok"}`.

| Méthode | Route | Succès |
| --- | --- | --- |
| POST | `/tasks` | 201, crée une tâche |
| GET | `/tasks` | 200, liste les tâches |
| GET | `/tasks/{task_id}` | 200, affiche une tâche |
| PATCH | `/tasks/{task_id}` | 200, modifie uniquement les champs envoyés |
| DELETE | `/tasks/{task_id}` | 204, supprime une tâche |

## Validation

- Le titre est obligatoire à la création. Une fois les espaces de début et de fin retirés, il doit faire 1 à 200 caractères.
- La description est facultative et limitée à 2 000 caractères. Un PATCH avec `"description": null` efface la description.
- Le statut vaut `todo`, `in_progress` ou `done`. Sa valeur par défaut est `todo`.
- Les valeurs nulles pour le titre et le statut et les champs inconnus sont refusés (422).
- Un identifiant de chemin invalide renvoie 422. Un identifiant valide mais absent renvoie 404.

## Tests

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

## Variables d’environnement

Copiez `.env.example` dans `.env` et ne commitez jamais `.env`. Le modèle documente `APP_ENV`, `LOG_LEVEL`, `DATABASE_URL` et `SECRET_KEY`. Cette version en mémoire ne charge pas ces variables.

## Structure

- `app/main.py` configure l’application et la route de santé.
- `app/schemas.py` définit les modèles et les règles de validation.
- `app/routers/tasks.py` implémente les routes et le stockage en mémoire.
- `tests/` contient les tests API et les fixtures.
