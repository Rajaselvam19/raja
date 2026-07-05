from pydantic import BaseModel
from typing import List, Dict, Any, Optional

class ReviewOut(BaseModel):
    id: int
    product_id: int
    rating: float
    positive_percent: float
    negative_percent: float
    pros: Optional[List[str]] = []
    cons: Optional[List[str]] = []

    class Config:
        from_attributes = True

class ProductOut(BaseModel):
    id: int
    name: str
    brand: str
    category_id: int
    price: float
    original_price: Optional[float] = None
    discount_percent: float
    specs: Optional[Dict[str, Any]] = {}
    image_url: Optional[str] = None
    rating: float
    review_count: int
    availability: bool
    amazon_link: Optional[str] = None
    stock: int
    reviews: List[ReviewOut] = []

    class Config:
        from_attributes = True

class WishlistOut(BaseModel):
    id: int
    user_id: int
    product_id: int
    product: ProductOut

    class Config:
        from_attributes = True
