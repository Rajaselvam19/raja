from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from models.database import get_db
from models.product import Product, Category
from schemas.product import ProductOut
from typing import List, Optional

router = APIRouter(prefix="/api/products", tags=["products"])

@router.get("", response_model=List[ProductOut])
def get_products(
    category: Optional[str] = None,
    brand: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Product)
    
    if category:
        # Join category and filter by slug or category name
        query = query.join(Category).filter(Category.slug == category)
        
    if brand:
        query = query.filter(Product.brand.ilike(brand))
        
    if min_price is not None:
        query = query.filter(Product.price >= min_price)
        
    if max_price is not None:
        query = query.filter(Product.price <= max_price)
        
    return query.all()

@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    return product

@router.get("/{product_id}/similar", response_model=List[ProductOut])
def get_similar_products(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    # Same category, similar price range (+/- 25%), exclude current product
    min_limit = product.price * 0.75
    max_limit = product.price * 1.25
    
    similar = db.query(Product).filter(
        Product.category_id == product.category_id,
        Product.id != product.id,
        Product.price >= min_limit,
        Product.price <= max_limit
    ).limit(5).all()
    
    # Fallback to general category products if no products fall into price bracket
    if not similar:
        similar = db.query(Product).filter(
            Product.category_id == product.category_id,
            Product.id != product.id
        ).limit(5).all()
        
    return similar
