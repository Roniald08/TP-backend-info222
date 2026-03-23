from pydantic import BaseModel, validator
from datetime import datetime
from typing import Optional

class ArticleCreate(BaseModel):
    title: str
    content: str
    author: str
    category: str
    tags: str

    @validator('title')
    def title_not_empty(cls, v):
        if not v.strip():
            raise ValueError('Le titre ne peut pas être vide')
        return v

    @validator('author')
    def author_not_empty(cls, v):
        if not v.strip():
            raise ValueError("L'auteur est obligatoire")
        return v

class ArticleUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    category: Optional[str] = None
    tags: Optional[str] = None

class ArticleResponse(ArticleCreate):
    id: int
    date: datetime

    class Config:
        from_attributes = True
