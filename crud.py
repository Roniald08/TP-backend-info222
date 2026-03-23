from sqlalchemy.orm import Session
from sqlalchemy import or_
from models import Article
from schemas import ArticleCreate, ArticleUpdate
from typing import Optional
import datetime

def create_article(db: Session, article: ArticleCreate):
    db_article = Article(**article.dict())
    db.add(db_article)
    db.commit()
    db.refresh(db_article)
    return db_article

def get_articles(db: Session, categorie: Optional[str] = None,
                 auteur: Optional[str] = None, date: Optional[str] = None):
    query = db.query(Article)
    if categorie:
        query = query.filter(Article.category == categorie)
    if auteur:
        query = query.filter(Article.author == auteur)
    if date:
        try:
            d = datetime.datetime.strptime(date, "%Y-%m-%d")
            query = query.filter(Article.date >= d, Article.date < d + datetime.timedelta(days=1))
        except ValueError:
            pass
    return query.all()

def get_article(db: Session, id: int):
    return db.query(Article).filter(Article.id == id).first()

def search_articles(db: Session, query: str):
    return db.query(Article).filter(
        or_(Article.title.contains(query), Article.content.contains(query))
    ).all()

def update_article(db: Session, id: int, article: ArticleUpdate):
    db_article = get_article(db, id)
    if not db_article:
        return None
    update_data = article.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_article, key, value)
    db.commit()
    db.refresh(db_article)
    return db_article

def delete_article(db: Session, id: int):
    article = get_article(db, id)
    if article:
        db.delete(article)
        db.commit()
    return article
