# TP Coord Front/Back

Ce dépôt contient une application fullstack (backend Flask + frontend Next.js) et des services (Postgres, Hasura). Ce README explique comment lancer le projet en local (avec ou sans Docker), exécuter les tests et configurer les variables d'environnement.

**Prérequis**
- Docker & Docker Compose (recommandé) ou Docker Desktop
- Python 3.10+ (pour exécution locale du backend)
- Node.js 18+ et npm (pour exécution locale du frontend)

**Ports exposés (par défaut)**
- Backend (Gunicorn) : 5005
- Frontend (Next.js) : 3001 (Docker) / 3000 (local dev)
- Hasura : 8080
- Postgres : 5440 (hôte -> conteneur 5432)

**Variables d'environnement**
Le projet utilise un fichier `.env` (référencé par `docker-compose.yaml`). Exemple minimal :

```
DB_NAME=course_fullstack
DB_USERNAME=postgres
DB_PASS=postgres
HASURA_ADMIN_SECRET=changeme
JWT_SECRET_KEY=changeme
DEBUG=True
```

Placez ce fichier `.env` à la racine du projet avant d'utiliser Docker Compose.

---

**Option A — Lancer tout avec Docker Compose (recommandé)**

Depuis la racine du projet :

```bash
docker compose up --build
```

- Cette commande va créer : la base Postgres, exécuter les migrations (service de migration), démarrer le backend, le frontend et Hasura.
- Accéder ensuite :
	- Backend API : http://localhost:5005 (les routes principales sont préfixées par `/api`, p.ex. `/api/product/`)
	- Frontend : http://localhost:3001
	- Hasura console : http://localhost:8080

Pour démarrer en arrière-plan :

```bash
docker compose up --build -d
```

Pour arrêter et supprimer les conteneurs :

```bash
docker compose down
```

---

**Option B — Lancer le backend localement (sans Docker)**

1. Créer un environnement virtuel et installer les dépendances :

```powershell
cd backend
python -m venv venv
venv\Scripts\Activate.ps1   # PowerShell
# ou venv\Scripts\activate   # cmd.exe
pip install -r requirements.txt
```

2. Créer un fichier `.env` si nécessaire (voir exemple ci-dessus) et effectuer les migrations :

```powershell
$env:FLASK_APP = "run.py"
flask db upgrade
```

3. Lancer le serveur de développement :

```powershell
python run.py
```

- Par défaut le serveur s'ouvrira sur `http://0.0.0.0:5000`.

---

**Option C — Lancer le frontend localement**

```bash
cd frontend
npm install
npm run dev
```

- Le frontend Next.js tourne par défaut sur `http://localhost:3000` (en local). Si vous voulez l'utiliser avec le backend en local, vérifiez les variables/URL du client (ex. fichier `frontend/src/lib` ou configuration d'API).

---

**Exécuter les tests (backend)**

Depuis le dossier `backend` :

```powershell
cd backend
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
```

- Les tests unitaires utilisent une base SQLite en mémoire (voir `backend/tests/test_api.py`).

Tests via Docker (recommandé, isolé) :

```bash
# installer pytest si nécessaire dans le conteneur, puis lancer les tests
docker compose exec backend_tp_coord_front_back python -m pip install pytest
docker compose exec backend_tp_coord_front_back python -m pytest tests/ -v
```

Note : les endpoints côté API sont exposés sous `/api` (ex. `GET /api/product/`). Les tests et le frontend sont alignés sur ce préfixe.

Script local d'aide :

J'ai ajouté `backend/run-dev.ps1` — utilitaire PowerShell pour créer un `venv`, installer les dépendances et lancer `pytest` en local :

```powershell
cd backend
.\run-dev.ps1
```

Ce script recherche Python (option `-PythonVersion`), crée `backend\venv`, installe `requirements.txt` et lance les tests.

---

**Dépannage rapide**
- Si Docker Compose ne trouve pas `.env`, créez-le à la racine.
- Si la migration `flask db upgrade` échoue, vérifier la connexion à la BDD et les variables d'environnement.
- Ports déjà utilisés : vérifiez que 5005/3001/8080/5440 ne sont pas occupés.

---

Si vous voulez, je peux :
- Ajouter un `docker-compose.override.yml` d'exemple pour le développement local.
- Créer un script PowerShell `run-dev.ps1` pour automatiser l'environnement local.
- Ajouter des instructions plus détaillées pour Hasura et la configuration JWT.

Indiquez ce que vous préférez comme suite.