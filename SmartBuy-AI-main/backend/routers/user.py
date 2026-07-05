from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import desc
from models.database import get_db
from models.product import Wishlist, SearchQuery, Product
from models.user import User
from schemas.product import WishlistOut
from schemas.ai import SearchQueryOut
from services.auth_service import get_current_user
from typing import List

router = APIRouter(prefix="/api/user", tags=["user"])

@router.post("/wishlist/{product_id}", response_model=WishlistOut)
def add_to_wishlist(
    product_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Verify product exists in database
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found."
        )
        
    # Check if item is already in user's wishlist
    item = db.query(Wishlist).filter(
        Wishlist.user_id == current_user.id,
        Wishlist.product_id == product_id
    ).first()
    if item:
        return item
        
    new_wishlist = Wishlist(
        user_id=current_user.id,
        product_id=product_id
    )
    db.add(new_wishlist)
    db.commit()
    db.refresh(new_wishlist)
    return new_wishlist

@router.delete("/wishlist/{product_id}")
def remove_from_wishlist(
    product_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    wishlist_item = db.query(Wishlist).filter(
        Wishlist.user_id == current_user.id,
        Wishlist.product_id == product_id
    ).first()
    if not wishlist_item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product is not in your wishlist."
        )
        
    db.delete(wishlist_item)
    db.commit()
    return {"message": "Product successfully removed from wishlist."}

@router.get("/wishlist", response_model=List[WishlistOut])
def get_wishlist(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return db.query(Wishlist).filter(Wishlist.user_id == current_user.id).all()

@router.get("/history", response_model=List[SearchQueryOut])
def get_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Retrieve user's past queries, ordered newest to oldest
    return db.query(SearchQuery).filter(
        SearchQuery.user_id == current_user.id
    ).order_by(desc(SearchQuery.created_at)).all()
