from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import desc, or_
from models.database import get_db
from models.product import Category, Product, SearchQuery, AIResult
from models.user import User
from schemas.ai import AIAnalyzeRequest, AIResultOut, AIWinnersRequest
from services.auth_service import get_current_user
from services.ai_service import get_ai_recommendations, get_deep_analysis
from typing import List

router = APIRouter(prefix="/api/ai", tags=["ai"])

@router.post("/analyze", response_model=List[AIResultOut])
def analyze_products(
    payload: AIAnalyzeRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # Find category in DB matching category slug or category name
    category_record = db.query(Category).filter(
        (Category.slug == payload.category.lower()) | (Category.name.ilike(payload.category))
    ).first()
    
    if not category_record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Category '{payload.category}' not found."
        )
        
    # Save the SearchQuery
    search_query = SearchQuery(
        user_id=current_user.id,
        category_id=category_record.id,
        budget_min=payload.budget_min,
        budget_max=payload.budget_max,
        brands=payload.brands,
        specifications=payload.specifications,
        other_preferences=payload.other_preferences
    )
    db.add(search_query)
    db.commit()
    db.refresh(search_query)
    
    # Filter products in DB
    query = db.query(Product).filter(Product.category_id == category_record.id)
    
    # Filter by brands if selected
    if payload.brands:
        brand_filters = [Product.brand.ilike(brand) for brand in payload.brands]
        query = query.filter(or_(*brand_filters))
        
    # Filter by budget range
    filtered_products = query.filter(
        Product.price >= payload.budget_min,
        Product.price <= payload.budget_max
    ).all()
    
    # UX Fallback: If strict filters return nothing, relax the brand and budget criteria
    # to guarantee the AI recommendation process has comparison materials.
    if not filtered_products:
        filtered_products = db.query(Product).filter(Product.category_id == category_record.id).all()
        
    if not filtered_products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No products found in database for this category."
        )
        
    # Format products for AI service input
    products_list = []
    for p in filtered_products:
        products_list.append({
            "id": p.id,
            "name": p.name,
            "brand": p.brand,
            "price": p.price,
            "original_price": p.original_price,
            "discount_percent": p.discount_percent,
            "specs": p.specs,
            "rating": p.rating,
            "review_count": p.review_count
        })
        
    requirements = {
        "budget_min": payload.budget_min,
        "budget_max": payload.budget_max,
        "brands": payload.brands,
        "specifications": payload.specifications,
        "other_preferences": payload.other_preferences
    }
    
    # Get recommendations from AI service
    recommendations = get_ai_recommendations(products_list, requirements)
    
    # Sort recommendations by match score descending
    recommendations = sorted(recommendations, key=lambda x: x.get("match_score", 0), reverse=True)
    
    # Save top 5 to AIResult table
    saved_results = []
    for idx, rec in enumerate(recommendations[:5]):
        prod_id = rec.get("product_id")
        prod = db.query(Product).filter(Product.id == prod_id).first()
        if not prod:
            continue
            
        ai_res = AIResult(
            query_id=search_query.id,
            product_id=prod_id,
            match_score=rec.get("match_score", 0),
            rank=idx + 1,
            ai_analysis={"reasoning": rec.get("reasoning", "")}
        )
        db.add(ai_res)
        saved_results.append(ai_res)
        
    db.commit()
    
    # Refresh to load relationships
    for res in saved_results:
        db.refresh(res)
        
    return saved_results

@router.post("/deep-analysis/{product_id}")
def deep_analyze_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found."
        )
        
    reviews_list = []
    for r in product.reviews:
        reviews_list.append({
            "rating": r.rating,
            "pros": r.pros,
            "cons": r.cons,
            "positive_percent": r.positive_percent,
            "negative_percent": r.negative_percent
        })
        
    product_dict = {
        "id": product.id,
        "name": product.name,
        "brand": product.brand,
        "price": product.price,
        "original_price": product.original_price,
        "discount_percent": product.discount_percent,
        "specs": product.specs,
        "rating": product.rating,
        "review_count": product.review_count
    }
    
    analysis = get_deep_analysis(product_dict, reviews_list)
    
    # Save the analysis in the latest AIResult record for this product if available
    latest_result = db.query(AIResult).filter(AIResult.product_id == product_id).order_by(desc(AIResult.created_at)).first()
    if latest_result:
        # Merge existing short reasoning into the deep analysis report
        if latest_result.ai_analysis and "reasoning" in latest_result.ai_analysis:
            analysis["reasoning"] = latest_result.ai_analysis["reasoning"]
        latest_result.ai_analysis = analysis
        db.commit()
        
    return analysis

@router.post("/winners")
def get_podium_winners(
    payload: AIWinnersRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    product_ids = payload.product_ids
    if not product_ids:
        return []
        
    winners = []
    for pid in product_ids:
        product = db.query(Product).filter(Product.id == pid).first()
        if not product:
            continue
            
        # Find user's latest query match score for this product
        latest_res = db.query(AIResult)\
            .join(SearchQuery)\
            .filter(SearchQuery.user_id == current_user.id, AIResult.product_id == pid)\
            .order_by(desc(AIResult.created_at))\
            .first()
            
        score = latest_res.match_score if latest_res else 75
        
        winners.append({
            "product_id": pid,
            "name": product.name,
            "brand": product.brand,
            "price": product.price,
            "match_score": score,
            "image_url": product.image_url
        })
        
    # Sort by match score descending
    winners = sorted(winners, key=lambda x: x["match_score"], reverse=True)
    
    # Assign ranks (up to top 3)
    podium = []
    for idx, win in enumerate(winners[:3]):
        win["rank"] = idx + 1
        podium.append(win)
        
    return podium
