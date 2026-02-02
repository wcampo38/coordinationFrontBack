# Documentation — Développeur

But : fournir les commandes et étapes minimales pour démarrer le projet en développement.

1) Prérequis
- Docker & Docker Compose
- Python 3.10+
- Node.js 18+ et npm

2) Structure importante
- `backend/` : code Flask, migrations, tests
- `frontend/` : application Next.js
- `docker-compose.yaml` : services (Postgres, backend, frontend, hasura)

3) Variables d'environnement
Créer un fichier `.env` à la racine contenant au minimum :

```
DB_NAME=course_fullstack
DB_USERNAME=postgres
DB_PASS=postgres
HASURA_ADMIN_SECRET=changeme
JWT_SECRET_KEY=changeme
DEBUG=True
```

4) Lancer la stack avec Docker (développement)

```bash
docker compose up --build
```

Accès :
- Backend : http://localhost:5005
- Frontend : http://localhost:3001
- Hasura : http://localhost:8080

Pour détacher :

```bash
docker compose up --build -d
```

Arrêter et supprimer :

```bash
docker compose down
```

5) Lancer uniquement le backend en local

```powershell
cd backend
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
# appliquer les migrations
$env:FLASK_APP = "run.py"
flask db upgrade
# lancer en dev
python run.py
```

6) Lancer le frontend en local

```bash
cd frontend
npm install
npm run dev
```

7) Tests (backend)

```powershell
cd backend
venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
```

Remarque : les tests utilisent une base SQLite en mémoire (voir `backend/tests/test_api.py`).

8) Commandes utiles
- Voir logs : `docker compose logs -f <service>`
- Exécuter une commande dans le container backend : `docker compose exec backend_tp_coord_front_back bash`
- Rebuild image backend : `docker compose build backend_tp_coord_front_back`

9) Migrations

Le service de migration (défini dans `docker-compose.yaml`) exécute `flask db upgrade` au démarrage. Pour lancer manuellement :

```powershell
cd backend
flask db upgrade
```

10) Dépannage rapide
- Si la BDD n'est pas accessible : vérifier `docker compose ps` et les logs du service DB
- Ports courants : 5005 (backend), 3001 (frontend Docker), 8080 (hasura), 5440 (Postgres hôte)

11) Propositions d'améliorations (optionnel)
- Ajouter `docker-compose.override.yml` pour le dev local
- Script `run-dev.ps1` pour préparer l'environnement backend

Fin.
