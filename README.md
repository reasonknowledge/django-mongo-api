# Django + MongoDB + JWT API

API REST Django avec MongoDB (via MongoEngine), authentification JWT et double authentification (admin + student). Gestion complète des administrateurs et étudiants.

---

## Fonctionnalités

- **MongoDB + MongoEngine** : Base de données NoSQL avec ORM MongoEngine
- **Authentification JWT** : Tokens d'accès et de rafraîchissement (Simple JWT)
- **Double auth** : Login pour admins ET students avec le même endpoint
- **API REST** : Django REST Framework avec ViewSets
- **Hashage bcrypt** : Mots de passe sécurisés avec bcrypt
- **Permissions** : `IsAdmin` et `IsAuthenticatedCustom` personnalisées
- **CORS** : Configuration pour frontend React/Vue/Angular

---

## Prérequis

- **Python** (3.10+) : [https://python.org](https://python.org)
- **MongoDB** (4.4+) : [https://www.mongodb.com](https://www.mongodb.com)
- **Git** : [https://git-scm.com](https://git-scm.com)
- **pip** : Gestionnaire de paquets Python

---

## Installation

### 1. Cloner et naviguer

```bash
cd django-mongo-api
```

### 2. Créer l'environnement virtuel

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

**Dépendances principales** :

- Django 5.x
- mongoengine 0.29.x
- djangorestframework 3.16.x
- djangorestframework-simplejwt 5.5.x
- djangorestframework-mongoengine 3.4.x
- django-cors-headers 4.9.x
- bcrypt 4.2.x

### 4. Configuration de MongoDB

1. **Démarrer MongoDB** :

```bash
# Windows (en tant qu'administrateur)
net start MongoDB

# macOS/Linux
sudo systemctl start mongod
```

2. **Vérifier la connexion** :

```bash
mongosh
> use djangomongodb
> exit
```

3. **Créer le fichier `.env`** à la racine :

```env
SECRET_KEY=votre_cle_secrete_django
DEBUG=True
```

4. **Configuration MongoDB dans `config/settings.py`** :

```python
DATABASES = {
    'default': {
        'ENGINE': 'djongo',
        'NAME': 'djangomongodb',
        'CLIENT': {
            'host': 'localhost',
            'port': 27017,
        }
    }
}
```

### 5. Créer le premier administrateur

```bash
python manage.py shell
```

```python
from management.models import Admin
import bcrypt

password = "password123"
hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

admin = Admin(
    email="admin@example.com",
    nom="Super Admin",
    role="admin",
    password=hashed.decode('utf-8')
)
admin.save()
print(f"Admin créé : {admin.email}")
exit()
```

---

## Démarrage

### Mode développement

```bash
python manage.py runserver
```

L'API démarre sur `http://localhost:8000`

---

## Architecture

### Flux d'authentification

```
Client
  ↓ POST /api/login/ (email + password)
Serveur Django
  ↓ Recherche Student → si non trouvé, recherche Admin
  ↓ Vérification bcrypt du mot de passe
  ↓ Génération JWT (access + refresh)
Client ← {refresh, access, user_type, user_id, user}
  ↓ Requêtes avec header : Authorization: Bearer <access_token>
Serveur ← Vérification JWT ← Réponse API
```

### Structure du projet

```
django-mongo-api/
├── manage.py                 # Commandes Django
├── requirements.txt          # Dépendances Python
├── .env                     # Variables d'environnement
├── .gitignore              # Exclusions Git
├── config/                  # Configuration Django
│   ├── __init__.py
│   ├── settings.py         # Paramètres (MongoDB, JWT, CORS)
│   ├── urls.py             # URLs racine
│   ├── asgi.py
│   └── wsgi.py
├── management/              # Application API
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── authentication.py   # Backend auth personnalisé
│   ├── models/             # Modèles MongoEngine
│   │   ├── __init__.py
│   │   ├── admin.py        # Document Admin
│   │   └── student.py      # Document Student
│   ├── permissions.py      # Permissions personnalisées
│   ├── serializers.py      # Sérializers MongoEngine
│   ├── urls.py             # URLs API
│   ├── views.py            # ViewSets et APIViews
│   └── tests.py
└── venv/                   # Environnement virtuel
```

---

## Modèles de données (MongoDB)

### Collection : `admins`

| Champ      | Type        | Description                 |
| ---------- | ----------- | --------------------------- |
| `_id`      | ObjectId    | Clé primaire MongoDB (auto) |
| `email`    | EmailField  | Email unique (identifiant)  |
| `nom`      | StringField | Nom de l'admin (requis)     |
| `role`     | StringField | Rôle (défaut: 'admin')      |
| `password` | StringField | Mot de passe hashé (bcrypt) |

### Collection : `students`

| Champ      | Type        | Description                 |
| ---------- | ----------- | --------------------------- |
| `_id`      | ObjectId    | Clé primaire MongoDB (auto) |
| `nom`      | StringField | Nom de l'étudiant           |
| `prenom`   | StringField | Prénom                      |
| `email`    | EmailField  | Email unique (requis)       |
| `filiere`  | StringField | Filière d'études            |
| `annee`    | DateField   | Année d'inscription         |
| `password` | StringField | Mot de passe hashé (bcrypt) |

---

## API Endpoints

### Base URL

```
http://localhost:8000/api/
```

### Authentification JWT

| Méthode | Endpoint          | Description              | Auth          |
| ------- | ----------------- | ------------------------ | ------------- |
| POST    | `/login/`         | Login (Student ou Admin) | Non           |
| POST    | `/token/refresh/` | Rafraîchir access token  | Refresh token |
| GET     | `/profile/`       | Profil utilisateur       | JWT           |

**Login Request** :

```json
{
  "email": "admin@example.com",
  "password": "password123"
}
```

**Login Response** (Admin) :

```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user_type": "admin",
  "user_id": "60d5...",
  "user": {
    "id": "60d5...",
    "email": "admin@example.com",
    "nom": "Super Admin",
    "role": "admin"
  }
}
```

### Gestion des Admins

| Méthode | Endpoint        | Description            | Auth                       |
| ------- | --------------- | ---------------------- | -------------------------- |
| GET     | `/admins/`      | Liste tous les admins  | JWT + Admin                |
| POST    | `/admins/`      | Créer un admin         | JWT + Admin (sauf premier) |
| GET     | `/admins/{id}/` | Détails d'un admin     | JWT + Admin                |
| PUT     | `/admins/{id}/` | Modifier un admin      | JWT + Admin                |
| PATCH   | `/admins/{id}/` | Modification partielle | JWT + Admin                |
| DELETE  | `/admins/{id}/` | Supprimer un admin     | JWT + Admin                |

### Gestion des Étudiants

| Méthode | Endpoint          | Description              | Auth        |
| ------- | ----------------- | ------------------------ | ----------- |
| GET     | `/students/`      | Liste tous les étudiants | JWT         |
| GET     | `/students/{id}/` | Détails d'un étudiant    | JWT         |
| POST    | `/students/`      | Créer un étudiant        | JWT + Admin |
| PUT     | `/students/{id}/` | Modifier un étudiant     | JWT + Admin |
| PATCH   | `/students/{id}/` | Modification partielle   | JWT + Admin |
| DELETE  | `/students/{id}/` | Supprimer un étudiant    | JWT + Admin |

---

## Permissions personnalisées

### IsAdmin

```python
# Vérifie que l'utilisateur a role == 'admin'
permission_classes = [IsAuthenticatedCustom, IsAdmin]
```

### IsAuthenticatedCustom

```python
# Vérifie que l'utilisateur existe (JWT valide)
permission_classes = [IsAuthenticatedCustom]
```

---

## Exemples de requêtes

### 1. Connexion (Login)

```bash
curl -X POST http://localhost:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "password": "password123"
  }'
```

### 2. Créer un étudiant (Admin uniquement)

```bash
curl -X POST http://localhost:8000/api/students/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc..." \
  -d '{
    "email": "student@example.com",
    "password": "password123",
    "nom": "Dupont",
    "prenom": "Marie",
    "filiere": "Informatique",
    "annee": "2024-09-01"
  }'
```

### 3. Lister les étudiants (authentifié)

```bash
curl -X GET http://localhost:8000/api/students/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc..."
```

### 4. Rafraîchir le token

```bash
curl -X POST http://localhost:8000/api/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }'
```

---

## Configuration JWT

**Paramètres dans `config/settings.py`** :

```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
}
```

| Token   | Durée      | Usage                           |
| ------- | ---------- | ------------------------------- |
| Access  | 60 minutes | Authentifier les requêtes API   |
| Refresh | 1 jour     | Obtenir un nouveau access token |

---

## Instructions de test

### Test 1 : Démarrer MongoDB

```bash
# Windows
net start MongoDB

# Vérifier
mongosh --eval "db.runCommand({connectionStatus: 1})"
```

### Test 2 : Créer le premier Admin

```bash
python manage.py shell
>>> from management.models import Admin
>>> import bcrypt
>>> password = "password123"
>>> hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
>>> admin = Admin(email="admin@test.com", nom="Admin", role="admin", password=hashed.decode('utf-8'))
>>> admin.save()
>>> exit()
```

### Test 3 : Login et CRUD

```bash
# 1. Login
curl -X POST http://localhost:8000/api/login/ \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@test.com", "password": "password123"}'

# 2. Utiliser le token pour créer un student
curl -X POST http://localhost:8000/api/students/ \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"email": "student@test.com", "password": "password123", "nom": "Test", "prenom": "Student"}'
```

---

## Commandes MongoDB utiles

```bash
# Se connecter à MongoDB
mongosh

# Voir les bases de données
show dbs

# Utiliser la base
use djangomongodb

# Voir les collections
show collections

# Voir les documents
db.admins.find().pretty()
db.students.find().pretty()

# Compter les documents
db.admins.countDocuments()
db.students.countDocuments()
```

---

## Dépannage

### Problème : "Cannot connect to MongoDB"

**Solutions** :

1. Vérifier que MongoDB est démarré : `net start MongoDB`
2. Vérifier le port 27017 : `mongosh --eval "db.runCommand({connectionStatus: 1})"`

### Problème : "Authentication credentials were not provided"

**Solution** : Ajouter le header Authorization :

```
Authorization: Bearer <votre_token>
```

---

## Technologies utilisées

| Technologie                     | Version | Usage                     |
| ------------------------------- | ------- | ------------------------- |
| Django                          | 5.x     | Framework web             |
| MongoEngine                     | 0.29.x  | ORM MongoDB               |
| Django REST Framework           | 3.16.x  | API REST                  |
| djangorestframework-mongoengine | 3.4.x   | Intégration MongoDB/DRF   |
| Simple JWT                      | 5.5.x   | Authentification JWT      |
| django-cors-headers             | 4.9.x   | CORS                      |
| bcrypt                          | 4.2.x   | Hashage des mots de passe |

---

## Ressources

- [Django REST Framework](https://www.django-rest-framework.org/)
- [MongoEngine Documentation](http://docs.mongoengine.org/)
- [djangorestframework-mongoengine](https://github.com/umutbozkurt/django-rest-framework-mongoengine)
- [Django REST Framework Simple JWT](https://django-rest-framework-simplejwt.readthedocs.io/)
- [MongoDB Documentation](https://docs.mongodb.com/)

---

## Licence

MIT
