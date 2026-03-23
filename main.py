from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import Optional
import models, crud, schemas
from database import SessionLocal, engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Blog API",
    description="API RESTful pour gérer un blog simple avec gestion des articles",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# CREATE
@app.post("/api/articles", response_model=schemas.ArticleResponse, status_code=201,
          summary="Créer un article", tags=["Articles"])
def create_article(article: schemas.ArticleCreate, db: Session = Depends(get_db)):
    return crud.create_article(db, article)

# READ ALL (with optional filters)
@app.get("/api/articles", response_model=list[schemas.ArticleResponse],
         summary="Lister tous les articles", tags=["Articles"])
def get_articles(
    categorie: Optional[str] = Query(None),
    auteur: Optional[str] = Query(None),
    date: Optional[str] = Query(None),
    db: Session = Depends(get_db)
):
    return crud.get_articles(db, categorie=categorie, auteur=auteur, date=date)

# SEARCH
@app.get("/api/articles/search", response_model=list[schemas.ArticleResponse],
         summary="Rechercher des articles", tags=["Articles"])
def search_articles(query: str = Query(..., description="Texte à rechercher"),
                    db: Session = Depends(get_db)):
    return crud.search_articles(db, query)

# READ ONE
@app.get("/api/articles/{id}", response_model=schemas.ArticleResponse,
         summary="Lire un article par ID", tags=["Articles"])
def get_article(id: int, db: Session = Depends(get_db)):
    article = crud.get_article(db, id)
    if not article:
        raise HTTPException(status_code=404, detail="Article non trouvé")
    return article

# UPDATE
@app.put("/api/articles/{id}", response_model=schemas.ArticleResponse,
         summary="Modifier un article", tags=["Articles"])
def update_article(id: int, article: schemas.ArticleUpdate, db: Session = Depends(get_db)):
    updated = crud.update_article(db, id, article)
    if not updated:
        raise HTTPException(status_code=404, detail="Article non trouvé")
    return updated

# DELETE
@app.delete("/api/articles/{id}", status_code=200,
            summary="Supprimer un article", tags=["Articles"])
def delete_article(id: int, db: Session = Depends(get_db)):
    article = crud.delete_article(db, id)
    if not article:
        raise HTTPException(status_code=404, detail="Article non trouvé")
    return {"message": "Article supprimé avec succès"}
