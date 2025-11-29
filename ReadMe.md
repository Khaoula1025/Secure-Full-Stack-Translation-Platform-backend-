# TalAIt Translation API - Backend

API de traduction sécurisée pour TalAIt, permettant la traduction automatique FR ↔ EN via Hugging Face.

## 📋 Table des matières

- [Vue d'ensemble](#vue-densemble)
- [Architecture](#architecture)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Configuration](#configuration)
- [Endpoints API](#endpoints-api)
- [Authentification JWT](#authentification-jwt)
- [Tests](#tests)
- [Docker](#docker)
- [Limites et Considérations](#limites-et-considérations)

## 🎯 Vue d'ensemble

API REST FastAPI qui fournit des services de traduction sécurisés en utilisant les modèles Hugging Face :
- **FR → EN** : `Helsinki-NLP/opus-mt-fr-en`
- **EN → FR** : `Helsinki-NLP/opus-mt-en-fr`

### Fonctionnalités principales

- ✅ Authentification JWT sécurisée
- ✅ Traduction bidirectionnelle FR ↔ EN
- ✅ Gestion des erreurs robuste
- ✅ Base de données PostgreSQL
- ✅ Documentation API automatique (Swagger)
- ✅ Tests unitaires
- ✅ Dockerisé

## 🏗️ Architecture

```
Secure-Full-Stack-Translation-Platform-backend-/
├── auth/
|     └── authHelper.py                
├── helperFunctions/
|     └── translate_model.py          
├── database.py           
├── models.py              
├── schemas.py             
├── main.py
|── test_api.py
├── .gitignore
├── requirements.txt
├── Dockerfile
└── README.md
```

## 📦 Prérequis

- Python 3.9+
- PostgreSQL 13+
- Token Hugging Face API (gratuit sur [huggingface.co](https://huggingface.co))

## 🚀 Installation

### 1. Cloner le projet

```bash
git clone https://github.com/Khaoula1025/Secure-Full-Stack-Translation-Platform-backend-.git
```

### 2. Créer un environnement virtuel

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate     # Windows
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configurer la base de données

Créer une base PostgreSQL :

```sql
CREATE DATABASE talait_db;
CREATE USER talait_user WITH PASSWORD 'votre_password';
```

## ⚙️ Configuration

Créer un fichier `.env` à la racine du backend :

```env
# Database
DATABASE_URL=postgresql://talait_user:votre_password@localhost:5432/talait_db

# JWT
SECRET_KEY=votre_secret_key_super_securisee_de_32_caracteres_minimum
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Hugging Face
HF_API_TOKEN=hf_votre_token_hugging_face
HF_API_URL=https://api-inference.huggingface.co/models

# Models
MODEL_FR_EN=Helsinki-NLP/opus-mt-fr-en
MODEL_EN_FR=Helsinki-NLP/opus-mt-en-fr

# API
API_HOST=0.0.0.0
API_PORT=8000
```

## 📡 Endpoints API

### Documentation interactive

Une fois l'API lancée, accédez à :
- **Swagger UI** : http://localhost:8000/docs
- **ReDoc** : http://localhost:8000/redoc

### Routes publiques

#### POST /register
Inscription d'un nouvel utilisateur.

**Request Body:**
```json
{
  "username": "user@example.com",
  "password": "SecurePassword123!"
}
```

**Response:**
```json
{
  "message": "User created successfully",
  "username": "user@example.com"
}
```

#### POST /login
Connexion et obtention du JWT.

**Request Body:**
```json
{
  "username": "user@example.com",
  "password": "SecurePassword123!"
}
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Routes protégées (JWT requis)

#### POST /translate
Traduction de texte.

**Headers:**
```
Authorization: Bearer <votre_jwt_token>
```

**Request Body:**
```json
{
  "text": "Bonjour le monde",
  "direction": "fr-en"
}
```

**Response:**
```json
{
  "original_text": "Bonjour le monde",
  "translated_text": "Hello world",
  "direction": "fr-en",
  "model_used": "Helsinki-NLP/opus-mt-fr-en"
}
```

### Codes d'erreur

| Code | Description |
|------|-------------|
| 200 | Succès |
| 401 | JWT manquant ou invalide |
| 400 | Données invalides |
| 422 | Erreur de validation |
| 503 | Service Hugging Face indisponible |
| 500 | Erreur serveur |

## 🔐 Authentification JWT

### Workflow

```
1. Client → POST /register (username, password)
   ↓
2. Server → Hash password + Save to DB
   ↓
3. Client → POST /login (username, password)
   ↓
4. Server → Verify credentials + Generate JWT
   ↓
5. Client → Store JWT (localStorage/cookie)
   ↓
6. Client → POST /translate + Header: Authorization: Bearer <JWT>
   ↓
7. Server → Verify JWT + Process translation
```

### Structure du JWT

```json
{
  "sub": "user@example.com",
  "exp": 1732824000
}
```

## 🧪 Tests

### Lancer tous les tests

```bash
pytest tests/ -v
```

### Tests spécifiques

```bash
# Tests d'authentification
pytest tests/test_auth.py -v

# Tests de traduction
pytest tests/test_translate.py -v
```


## 🐳 Docker

### Build l'image

```bash
docker build -t talait-backend .
```

### Lancer le conteneur seul

```bash
docker run -p 8000:8000 --env-file .env talait-backend
```

### Avec docker-compose (depuis le frontend)

Le fichier `docker-compose.yml` se trouve dans le répertoire frontend et lance automatiquement :
- Backend (FastAPI)
- Frontend (Next.js)
- PostgreSQL

```bash
cd ../frontend
docker-compose up --build
```

## 🔧 Développement

### Lancer le serveur en mode développement

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## ⚠️ Limites et Considérations

### Limites de Hugging Face Inference API

- **Rate limiting** : Limité à un certain nombre de requêtes/minute (gratuit)
- **Cold start** : Premier appel peut prendre 10-20 secondes
- **Timeout** : Configurer un timeout de 30 secondes minimum
- **Disponibilité** : Peut retourner 503 si le modèle est en cours de chargement
### Sécurité
- ✅ JWT avec expiration
- ✅ Variables sensibles dans .env
- ✅ Validation des entrées avec Pydantic
- ⚠️ En production : configurer CORS correctement
- ⚠️ En production : utiliser HTTPS uniquement

## 📞 Support

Pour toute question technique :
- Consulter la documentation Swagger : `/docs`
- Tester avec Postman (collection fournie)
