# 📝 Blog API — FastAPI + SQLite

API RESTful développée avec **FastAPI** et **SQLite** pour la gestion d'un blog simple.
Projet réalisé dans le cadre du TAF 1 — INF222 EC1, Développement Backend.

---

## 🚀 Technologies utilisées

| Outil | Rôle |
|---|---|
| Python 3.10+ | Langage principal |
| FastAPI | Framework web |
| SQLAlchemy | ORM (mapping base de données) |
| SQLite | Base de données locale |
| Pydantic | Validation des données |
| Uvicorn | Serveur ASGI |
| Swagger UI | Documentation interactive |

---

## 📁 Structure du projet

```
blog_api/
├── main.py        # Point d'entrée, définition des routes
├── database.py    # Configuration de la base de données
├── models.py      # Modèle SQLAlchemy (table articles)
├── schemas.py     # Schémas Pydantic (validation)
├── crud.py        # Opérations CRUD
├── blog.db        # Base de données SQLite (générée automatiquement)
└── README.md
```

---

## ⚙️ Installation & Lancement

### 1. Cloner le projet
```bash
git clone https://github.com/<votre-username>/blog-api-fastapi.git
cd blog-api-fastapi
```

### 2. Créer un environnement virtuel
```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Installer les dépendances
```bash
pip install fastapi uvicorn sqlalchemy pydantic
```

### 4. Lancer le serveur
```bash
uvicorn main:app --reload
```

Le serveur démarre sur : **http://localhost:8000**

---

## 📖 Documentation Swagger

Accéder à la documentation interactive :

- **Swagger UI** : http://localhost:8000/docs
- **ReDoc** : http://localhost:8000/redoc

---

## 🔗 Endpoints disponibles

### Créer un article
```http
POST /api/articles
Content-Type: application/json

{
  "title": "Mon premier article",
  "content": "Contenu de l'article...",
  "author": "NCHARE NJUTAP Roniald",
  "category": "Tech",
  "tags": "python, api, fastapi"
}
```
**Réponse 201 Created :**
```json
{
  "id": 1,
  "title": "Mon premier article",
  "content": "Contenu de l'article...",
  "author": "NCHARE NJUTAP Roniald",
  "category": "Tech",
  "tags": "python, api, fastapi",
  "date": "2026-03-23T10:00:00"
}
```

---

### Lister tous les articles
```http
GET /api/articles
```
**Filtres optionnels :**
```http
GET /api/articles?categorie=Tech
GET /api/articles?auteur=NCHARE
GET /api/articles?date=2026-03-23
GET /api/articles?categorie=Tech&date=2026-03-23
```

---

### Lire un article par ID
```http
GET /api/articles/1
```
**Réponse 200 OK** ou **404 Not Found**

---

### Modifier un article
```http
PUT /api/articles/1
Content-Type: application/json

{
  "title": "Titre mis à jour",
  "category": "Backend"
}
```

---

### Supprimer un article
```http
DELETE /api/articles/1
```
**Réponse :**
```json
{ "message": "Article supprimé avec succès" }
```

---

### Rechercher des articles
```http
GET /api/articles/search?query=python
```
Recherche dans le **titre** et le **contenu** des articles.

---

## ✅ Codes HTTP utilisés

| Code | Signification |
|---|---|
| 200 | OK — Requête réussie |
| 201 | Created — Ressource créée avec succès |
| 400 | Bad Request — Requête mal formée |
| 404 | Not Found — Article introuvable |
| 500 | Internal Server Error — Erreur serveur |

---

## 🛡️ Validations appliquées

- Le **titre** ne peut pas être vide
- L'**auteur** est obligatoire
- Le **contenu** est obligatoire
- La **date** est générée automatiquement à la création

---

## 👨‍💻 Auteur

**NCHARE NJUTAP Roniald**  
Niveau 2 — Filière Informatique  
UE INF222 — EC1 Développement Backend
