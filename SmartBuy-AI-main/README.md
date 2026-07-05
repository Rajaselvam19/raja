# SmartBuy AI - AI-Powered Shopping Assistant

SmartBuy AI is a complete full-stack shopping assistant web application built entirely using **Python** (FastAPI backend and Streamlit frontend) — with zero JavaScript. It utilizes the Anthropic Claude API to provide intelligent product recommendations, deep product/review analysis, and automated comparison matching.

## Features
- **User Authentication**: JWT-based secure signup, login, and profile validation.
- **Smart Category Grid**: Clean, responsive layout for browsing categories.
- **AI Recommendation Engine**: Filters products matching your budget and brands, then uses Claude to score and rank them based on custom specifications and preferences.
- **5-Agent Deep Product Analysis**:
  - *Product Agent*: Extracts core pros and cons.
  - *Review Agent*: Performs sentiment analysis on reviews, outputting positive/negative percentages.
  - *Price Agent*: Evaluates prices and trends, determining if a product is worth buying now.
  - *Recommendation Agent*: Summarizes why you should buy it and lists alternatives.
  - *Decision Agent*: Formulates a final recommendation score and verdict.
- **Podium Comparison**: Visually compares top 3 choices on a podium layout.
- **Wishlist & History**: Save favorite products and view your past search queries.

---

## Tech Stack
- **Backend**: FastAPI + SQLAlchemy ORM (SQLite database)
- **Frontend**: Streamlit multi-page application
- **AI Integration**: Anthropic Claude API (`anthropic` Python SDK)
- **Auth**: Passlib (bcrypt hashing) + Python-Jose (JWT tokens)
- **HTTP Client**: Requests

---

## Folder Structure
```
/smartbuy_ai
  /backend
    /core
      config.py
      security.py
    /models
      database.py
      user.py
      product.py
    /routers
      auth.py
      categories.py
      products.py
      ai.py
      user.py
    /schemas
      auth.py
      category.py
      product.py
      ai.py
    /services
      ai_service.py
    main.py
    seed_data.py
    requirements.txt
  /frontend
    /pages
      1_Dashboard.py
      2_Requirements.py
      3_Results.py
      4_ProductDetail.py
      5_Winners.py
    /utils
      api_client.py
      auth_helper.py
    /assets
      (generated product images)
    app.py
    styles.py
    requirements.txt
  .env
  README.md
  .gitignore
```

---

## Setup and Running

### 1. Prerequisites
Make sure you have Python 3.8+ installed.

### 2. Configure Environment Variables
Open the `.env` file in the root directory and add your Anthropic API Key:
```env
ANTHROPIC_API_KEY=your_actual_anthropic_api_key
```

### 3. Start Backend API
```bash
# Navigate to the backend directory
cd backend

# Install dependencies
pip install -r requirements.txt

# Seed the database (creates 15+ mock laptops with detailed reviews)
python seed_data.py

# Start the FastAPI server on port 8000
uvicorn main:app --reload
```
The API documentation will be available at: http://localhost:8000/docs

### 4. Start Frontend UI
Open a new terminal window:
```bash
# Navigate to the frontend directory
cd frontend

# Install dependencies
pip install -r requirements.txt

# Start the Streamlit application on port 8501
streamlit run app.py
```
The UI will automatically open in your browser at: http://localhost:8501

---

## Pushing to GitHub

To push this project to your GitHub repository:

1. Initialize git and commit files:
   ```bash
   git init
   git add .
   git commit -m "Initial commit of SmartBuy AI"
   ```
2. Create a new repository on GitHub (keep it public or private).
3. Copy the repository URL, then run:
   ```bash
   git remote add origin <your-github-repo-url>
   git branch -M main
   git push -u origin main
   ```
*(Note: The `.gitignore` file automatically excludes the local database (`smartbuy_ai.db`), python cache folders, virtual environments, and your `.env` credentials file to protect your API keys from being leaked).*
