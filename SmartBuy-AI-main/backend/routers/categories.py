from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models.database import get_db
from models.product import Category
from schemas.category import CategoryOut
from typing import List

router = APIRouter(prefix="/api/categories", tags=["categories"])

@router.get("", response_model=List[CategoryOut])
def get_categories(db: Session = Depends(get_db)):
    return db.query(Category).all()
