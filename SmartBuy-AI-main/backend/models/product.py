from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey, JSON, DateTime
from sqlalchemy.orm import relationship
from models.database import Base

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    icon_name = Column(String, nullable=True)
    slug = Column(String, unique=True, index=True, nullable=False)

    products = relationship("Product", back_populates="category", cascade="all, delete-orphan")
    search_queries = relationship("SearchQuery", back_populates="category")

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    brand = Column(String, index=True, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    price = Column(Float, nullable=False)
    original_price = Column(Float, nullable=True)
    discount_percent = Column(Float, default=0.0)
    specs = Column(JSON, nullable=True)  # Dictionary of specifications (e.g. {"RAM": "16GB", ...})
    image_url = Column(String, nullable=True)
    rating = Column(Float, default=0.0)
    review_count = Column(Integer, default=0)
    availability = Column(Boolean, default=True)
    amazon_link = Column(String, nullable=True)
    stock = Column(Integer, default=0)

    category = relationship("Category", back_populates="products")
    reviews = relationship("Review", back_populates="product", cascade="all, delete-orphan")
    wishlist_entries = relationship("Wishlist", back_populates="product", cascade="all, delete-orphan")
    ai_results = relationship("AIResult", back_populates="product", cascade="all, delete-orphan")

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    rating = Column(Float, nullable=False)
    positive_percent = Column(Float, default=0.0)
    negative_percent = Column(Float, default=0.0)
    pros = Column(JSON, nullable=True)  # List of strings
    cons = Column(JSON, nullable=True)  # List of strings

    product = relationship("Product", back_populates="reviews")

class SearchQuery(Base):
    __tablename__ = "search_queries"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
    budget_min = Column(Float, nullable=False)
    budget_max = Column(Float, nullable=False)
    brands = Column(JSON, nullable=True)  # List of strings
    specifications = Column(String, nullable=True)
    other_preferences = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="search_queries")
    category = relationship("Category", back_populates="search_queries")
    ai_results = relationship("AIResult", back_populates="query", cascade="all, delete-orphan")

class AIResult(Base):
    __tablename__ = "ai_results"

    id = Column(Integer, primary_key=True, index=True)
    query_id = Column(Integer, ForeignKey("search_queries.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    match_score = Column(Integer, nullable=False)
    ai_analysis = Column(JSON, nullable=True)  # Stores 5-agent breakdown
    rank = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    query = relationship("SearchQuery", back_populates="ai_results")
    product = relationship("Product", back_populates="ai_results")

class Wishlist(Base):
    __tablename__ = "wishlist"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)

    user = relationship("User", back_populates="wishlist_items")
    product = relationship("Product", back_populates="wishlist_entries")
