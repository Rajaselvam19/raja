import anthropic
import json
import logging
from typing import List, Dict, Any, Optional
from core.config import settings

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Anthropic Client
api_key = settings.ANTHROPIC_API_KEY
is_mock = False

if not api_key or api_key == "your_anthropic_api_key_here" or api_key == "":
    logger.warning("ANTHROPIC_API_KEY not configured. Running in Mock/Simulated AI mode.")
    is_mock = True
    client = None
else:
    try:
        client = anthropic.Anthropic(api_key=api_key)
    except Exception as e:
        logger.error(f"Failed to initialize Anthropic client: {e}. Falling back to Mock mode.")
        is_mock = True
        client = None

def clean_json_text(text: str) -> str:
    """Removes code blocks and tags around JSON response if any."""
    text = text.strip()
    if text.startswith("```json"):
        text = text[7:]
    elif text.startswith("```"):
        text = text[3:]
    if text.endswith("```"):
        text = text[:-3]
    return text.strip()

def get_mock_recommendations(products: List[Dict[str, Any]], requirements: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Generates intelligent simulated matching scores for mock runs."""
    results = []
    budget_min = requirements.get("budget_min", 0)
    budget_max = requirements.get("budget_max", 999999)
    preferred_brands = [b.lower() for b in requirements.get("brands", [])]
    specs_query = requirements.get("specifications", "").lower()
    other_query = requirements.get("other_preferences", "").lower()

    for prod in products:
        score = 75  # Base match
        reasons = []

        price = prod.get("price", 0)
        brand = prod.get("brand", "").lower()
        name = prod.get("name", "")

        # Brand matching
        if preferred_brands:
            if brand in preferred_brands:
                score += 15
                reasons.append(f"Matches preferred brand {prod.get('brand')}")
            else:
                score -= 10
                reasons.append(f"Brand is {prod.get('brand')}")
        else:
            reasons.append("Good brand choice")

        # Budget matching
        if budget_min <= price <= budget_max:
            score += 10
            reasons.append("Fits comfortably in your budget")
        elif price < budget_min:
            score += 5
            reasons.append("Highly affordable (below budget)")
        else:
            score -= 15
            reasons.append(f"Exceeds budget max by ${int(price - budget_max)}")

        # Specification queries
        specs_data = str(prod.get("specs", {})).lower()
        if specs_query:
            matched = False
            for word in specs_query.split():
                if len(word) > 2 and word in specs_data:
                    matched = True
            if matched:
                score += 8
                reasons.append("Matches specs preferences")
            else:
                score -= 5

        # Other preferences queries
        if other_query:
            matched = False
            for word in other_query.split():
                if len(word) > 2 and (word in name.lower() or word in specs_data):
                    matched = True
            if matched:
                score += 5
                reasons.append("Aligned with other preferences")

        # Clamp score 0 to 100
        score = max(55, min(98, score))
        reasoning = ", ".join(reasons) + "."
        results.append({
            "product_id": prod.get("id"),
            "match_score": int(score),
            "reasoning": reasoning
        })

    # Sort by match score descending
    return sorted(results, key=lambda x: x["match_score"], reverse=True)

def get_ai_recommendations(products: List[Dict[str, Any]], requirements: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Queries Claude Sonnet to score and rank products based on user requirements."""
    if is_mock or client is None:
        logger.info("Executing mock AI recommendations.")
        return get_mock_recommendations(products, requirements)

    # Convert products to a more compact form to save tokens
    compact_products = []
    for p in products:
        compact_products.append({
            "id": p.get("id"),
            "name": p.get("name"),
            "brand": p.get("brand"),
            "price": p.get("price"),
            "discount_percent": p.get("discount_percent"),
            "specs": p.get("specs"),
            "rating": p.get("rating"),
            "review_count": p.get("review_count")
        })

    prompt = f"""
    You are a product recommendation AI. Given these products: {json.dumps(compact_products)}
    And user requirements: {json.dumps(requirements)}
    Return ONLY a valid JSON array (no markdown code blocks, no explanation, no text outside the JSON) with format:
    [{{"product_id": <int>, "match_score": <int 0-100>, "reasoning": "<short text>"}}]
    Rank by how well each product matches budget, brand, and specifications.
    """
    try:
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1500,
            messages=[{"role": "user", "content": prompt}]
        )
        result_text = clean_json_text(response.content[0].text)
        return json.loads(result_text)
    except Exception as e:
        logger.error(f"Claude API recommendation failed: {e}. Falling back to mock recommendations.")
        return get_mock_recommendations(products, requirements)

def get_mock_deep_analysis(product: Dict[str, Any], reviews: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Generates simulated 5-agent breakdown."""
    name = product.get("name", "Product")
    brand = product.get("brand", "Brand")
    price = product.get("price", 0)
    rating = product.get("rating", 4.0)

    # Aggregate pros/cons from reviews
    all_pros = []
    all_cons = []
    pos_pct = 82
    neg_pct = 18

    if reviews:
        for rev in reviews:
            all_pros.extend(rev.get("pros", []))
            all_cons.extend(rev.get("cons", []))
        pos_pct = int(sum(1 for r in reviews if r.get("rating", 0) >= 4.0) / len(reviews) * 100)
        neg_pct = 100 - pos_pct

    if not all_pros:
        all_pros = ["Excellent display clarity", "Outstanding build quality", "Very fast loading times"]
    if not all_cons:
        all_cons = ["Average battery life under stress", "Limited availability"]

    all_pros = list(set(all_pros))[:4]
    all_cons = list(set(all_cons))[:3]

    return {
        "product_agent": {
            "pros": all_pros,
            "cons": all_cons
        },
        "review_agent": {
            "positive_pct": pos_pct,
            "negative_pct": neg_pct,
            "overall_rating": float(rating),
            "summary": f"Users overwhelmingly praise the {name} for performance, but highlight thermal outputs."
        },
        "price_agent": {
            "current_price": float(price),
            "lowest_price": round(price * 0.94, 2),
            "trend": "steady",
            "worth_buying": price <= product.get("original_price", price),
            "note": f"Currently priced at ${price} with a discount of {product.get('discount_percent', 0)}%."
        },
        "recommendation_agent": {
            "why_this_product": f"High specs configuration makes {name} a solid recommendation in this brand category.",
            "who_should_buy": ["Students", "Power Users", "Office Workers"],
            "alternatives": [f"{brand} Alternative", "Generic Brand Pro"]
        },
        "decision_agent": {
            "final_score": int(rating * 20),
            "verdict": "highly recommended" if rating >= 4.3 else "buy now",
            "confidence_pct": 90
        }
    }

def get_deep_analysis(product: Dict[str, Any], reviews: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Queries Claude Sonnet to output the structured 5-agent JSON breakdown."""
    if is_mock or client is None:
        logger.info("Executing mock deep analysis.")
        return get_mock_deep_analysis(product, reviews)

    prompt = f"""
    You are an expert product analyst. Given this product details:
    {json.dumps(product)}
    
    And its user reviews:
    {json.dumps(reviews)}
    
    Perform a multi-agent deep analysis. Return ONLY a valid JSON object (no markdown, no explanation, no outer text) with the following structure:
    {{
      "product_agent": {{
        "pros": ["list of key advantages"],
        "cons": ["list of key disadvantages"]
      }},
      "review_agent": {{
        "positive_pct": <int 0-100 representing positive sentiment percent>,
        "negative_pct": <int 0-100 representing negative sentiment percent>,
        "overall_rating": <float 0-5 representing customer sentiment rating>,
        "summary": "<one sentence review consensus summary>"
      }},
      "price_agent": {{
        "current_price": <float>,
        "lowest_price": <float representing estimated lowest historical price>,
        "trend": "<'steady' or 'rising' or 'falling'>",
        "worth_buying": <bool>,
        "note": "<brief pricing analysis context note>"
      }},
      "recommendation_agent": {{
        "why_this_product": "<specific reasoning justifying purchase>",
        "who_should_buy": ["audience target list"],
        "alternatives": ["similar model names"]
      }},
      "decision_agent": {{
        "final_score": <int 0-100 recommendation confidence score>,
        "verdict": "<'buy now', 'wait for discount', 'skip', or 'highly recommended'>",
        "confidence_pct": <int 0-100 developer conviction level>
      }}
    }}
    """
    try:
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2000,
            messages=[{"role": "user", "content": prompt}]
        )
        result_text = clean_json_text(response.content[0].text)
        return json.loads(result_text)
    except Exception as e:
        logger.error(f"Claude deep analysis failed: {e}. Falling back to mock deep analysis.")
        return get_mock_deep_analysis(product, reviews)
