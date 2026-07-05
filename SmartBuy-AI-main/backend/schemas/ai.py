from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime
from schemas.product import ProductOut

class AIAnalyzeRequest(BaseModel):
    category: str  # category slug or name
    budget_min: float
    budget_max: float
    brands: List[str] = []
    specifications: str = ""
    other_preferences: str = ""

class AIAnalyzeResponse(BaseModel):
    product_id: int
    match_score: int
    reasoning: str

class AIResultOut(BaseModel):
    id: int
    query_id: int
    product_id: int
    match_score: int
    ai_analysis: Optional[Dict[str, Any]] = None  # Stores the 5-agent breakdown
    rank: int
    created_at: datetime
    product: ProductOut

    class Config:
        from_attributes = True

class SearchQueryOut(BaseModel):
    id: int
    user_id: int
    category_id: int
    budget_min: float
    budget_max: float
    brands: Optional[List[str]] = []
    specifications: Optional[str] = ""
    other_preferences: Optional[str] = ""
    created_at: datetime
    ai_results: List[AIResultOut] = []

    class Config:
        from_attributes = True

class AIWinnersRequest(BaseModel):
    product_ids: List[int]
