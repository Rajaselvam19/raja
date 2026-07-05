import requests
import streamlit as st
from typing import Dict, List, Any, Optional

BACKEND_URL = "http://localhost:8000"

def get_headers() -> Dict[str, str]:
    """Retrieves session JWT token and constructs request headers."""
    headers = {}
    if "token" in st.session_state and st.session_state["token"]:
        headers["Authorization"] = f"Bearer {st.session_state['token']}"
    return headers

def login(email: str, password: str) -> Optional[str]:
    """Sends login credentials to API and stores JWT in session state."""
    url = f"{BACKEND_URL}/api/auth/login"
    data = {"username": email, "password": password}
    try:
        response = requests.post(url, data=data)
        if response.status_code == 200:
            token_data = response.json()
            st.session_state["token"] = token_data["access_token"]
            return token_data["access_token"]
        return None
    except Exception:
        return None

def register(name: str, email: str, password: str) -> bool:
    """Creates a new user profile on the backend."""
    url = f"{BACKEND_URL}/api/auth/register"
    data = {"name": name, "email": email, "password": password}
    try:
        response = requests.post(url, json=data)
        return response.status_code == 201
    except Exception:
        return False

def get_me() -> Optional[Dict[str, Any]]:
    """Fetches details of the currently authenticated user."""
    url = f"{BACKEND_URL}/api/auth/me"
    try:
        response = requests.get(url, headers=get_headers())
        if response.status_code == 200:
            return response.json()
        return None
    except Exception:
        return None

def get_categories() -> List[Dict[str, Any]]:
    """Retrieves all product categories."""
    url = f"{BACKEND_URL}/api/categories"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        return []
    except Exception:
        return []

def get_products(category: Optional[str] = None, brand: Optional[str] = None, min_price: Optional[float] = None, max_price: Optional[float] = None) -> List[Dict[str, Any]]:
    """Queries and filters products based on criteria."""
    url = f"{BACKEND_URL}/api/products"
    params = {}
    if category:
        params["category"] = category
    if brand:
        params["brand"] = brand
    if min_price is not None:
        params["min_price"] = min_price
    if max_price is not None:
        params["max_price"] = max_price
    try:
        response = requests.get(url, params=params)
        if response.status_code == 200:
            return response.json()
        return []
    except Exception:
        return []

def get_product(product_id: int) -> Optional[Dict[str, Any]]:
    """Retrieves detailed product record by ID."""
    url = f"{BACKEND_URL}/api/products/{product_id}"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        return None
    except Exception:
        return None

def get_similar_products(product_id: int) -> List[Dict[str, Any]]:
    """Retrieves alternative products in similar price bracket."""
    url = f"{BACKEND_URL}/api/products/{product_id}/similar"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        return []
    except Exception:
        return []

def analyze_products(category: str, budget_min: float, budget_max: float, brands: List[str], specifications: str, other_preferences: str) -> List[Dict[str, Any]]:
    """Submits search criteria to API to trigger AI recommender scoring."""
    url = f"{BACKEND_URL}/api/ai/analyze"
    data = {
        "category": category,
        "budget_min": budget_min,
        "budget_max": budget_max,
        "brands": brands,
        "specifications": specifications,
        "other_preferences": other_preferences
    }
    try:
        response = requests.post(url, json=data, headers=get_headers())
        if response.status_code == 200:
            return response.json()
        return []
    except Exception:
        return []

def deep_analyze_product(product_id: int) -> Optional[Dict[str, Any]]:
    """Launches 5-agent review breakdown of specified product."""
    url = f"{BACKEND_URL}/api/ai/deep-analysis/{product_id}"
    try:
        response = requests.post(url, headers=get_headers())
        if response.status_code == 200:
            return response.json()
        return None
    except Exception:
        return None

def get_winners(product_ids: List[int]) -> List[Dict[str, Any]]:
    """Returns top 3 products formatted for podium display."""
    url = f"{BACKEND_URL}/api/ai/winners"
    data = {"product_ids": product_ids}
    try:
        response = requests.post(url, json=data, headers=get_headers())
        if response.status_code == 200:
            return response.json()
        return []
    except Exception:
        return []

def add_to_wishlist(product_id: int) -> bool:
    """Adds product to user wishlist."""
    url = f"{BACKEND_URL}/api/user/wishlist/{product_id}"
    try:
        response = requests.post(url, headers=get_headers())
        return response.status_code == 200
    except Exception:
        return False

def remove_from_wishlist(product_id: int) -> bool:
    """Deletes product from user wishlist."""
    url = f"{BACKEND_URL}/api/user/wishlist/{product_id}"
    try:
        response = requests.delete(url, headers=get_headers())
        return response.status_code == 200
    except Exception:
        return False

def get_wishlist() -> List[Dict[str, Any]]:
    """Fetches user's saved wishlist products."""
    url = f"{BACKEND_URL}/api/user/wishlist"
    try:
        response = requests.get(url, headers=get_headers())
        if response.status_code == 200:
            return response.json()
        return []
    except Exception:
        return []

def get_history() -> List[Dict[str, Any]]:
    """Fetches user's search query log."""
    url = f"{BACKEND_URL}/api/user/history"
    try:
        response = requests.get(url, headers=get_headers())
        if response.status_code == 200:
            return response.json()
        return []
    except Exception:
        return []
