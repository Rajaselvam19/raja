from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models.database import engine, Base
from models.user import User
from models.product import Category, Product, Review, SearchQuery, AIResult, Wishlist
from routers import auth, categories, products, ai, user

# Initialize database tables on application start
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="SmartBuy AI API",
    description="Backend API for the SmartBuy AI Shopping Assistant application.",
    version="1.0.0"
)

# CORS config to allow Streamlit frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(categories.router)
app.include_router(products.router)
app.include_router(ai.router)
app.include_router(user.router)

@app.get("/")
def index():
    return {
        "status": "online",
        "message": "Welcome to SmartBuy AI API. Please visit /docs for API documentation."
    }
