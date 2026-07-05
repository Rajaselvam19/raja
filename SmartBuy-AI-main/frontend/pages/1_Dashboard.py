import streamlit as st
from styles import apply_styles
from utils import api_client, auth_helper

st.set_page_config(
    page_title="SmartBuy AI - Dashboard",
    page_icon="💻",
    layout="wide"
)

apply_styles()

# Protect route
if not auth_helper.is_logged_in() or st.session_state["user"] is None:
    st.warning("Please login first to access the dashboard.")
    st.switch_page("app.py")

user = st.session_state["user"]

# Sidebar Navigation Panel
with st.sidebar:
    st.markdown(f"### 👋 Hello, {user['name']}!")
    st.markdown(f"📧 `{user['email']}`")
    st.divider()
    
    # Navigation Modes in Sidebar
    nav_mode = st.radio("Navigation", ["Browse Categories", "My Wishlist", "Search History"])
    
    st.divider()
    if st.button("🚪 Log Out", use_container_width=True):
        auth_helper.logout()
        st.success("Logged out successfully.")
        st.switch_page("app.py")

# Render content based on selected Navigation mode
if nav_mode == "Browse Categories":
    st.markdown("<h1 style='color: #7C3AED;'>Search Categories</h1>", unsafe_allow_html=True)
    st.markdown("Select a category below to input your budget, brand preferences, and custom specifications.")
    st.divider()
    
    # Fetch categories from API
    categories = api_client.get_categories()
    if not categories:
        # Fallback list if API fails
        categories = [
            {"name": "Mobiles", "slug": "mobiles", "icon_name": "📱"},
            {"name": "Laptops", "slug": "laptops", "icon_name": "💻"},
            {"name": "Tablets", "slug": "tablets", "icon_name": "📟"},
            {"name": "Smart Watches", "slug": "smart-watches", "icon_name": "⌚"},
            {"name": "Headphones", "slug": "headphones", "icon_name": "🎧"},
            {"name": "Cameras", "slug": "cameras", "icon_name": "📷"},
            {"name": "TVs", "slug": "tvs", "icon_name": "📺"},
            {"name": "Home Appliances", "slug": "home-appliances", "icon_name": "🏠"},
            {"name": "Kitchen Appliances", "slug": "kitchen-appliances", "icon_name": "🍳"},
            {"name": "Furniture", "slug": "furniture", "icon_name": "🛋️"},
            {"name": "Clothing", "slug": "clothing", "icon_name": "👕"},
            {"name": "Shoes", "slug": "shoes", "icon_name": "👟"},
            {"name": "Beauty Products", "slug": "beauty-products", "icon_name": "💄"},
            {"name": "Grocery", "slug": "grocery", "icon_name": "🍎"},
            {"name": "Books", "slug": "books", "icon_name": "📚"},
            {"name": "Gaming", "slug": "gaming", "icon_name": "🎮"},
            {"name": "Car Accessories", "slug": "car-accessories", "icon_name": "🚗"},
            {"name": "Bike Accessories", "slug": "bike-accessories", "icon_name": "🏍️"},
            {"name": "Fitness Equipment", "slug": "fitness-equipment", "icon_name": "🏋️"},
            {"name": "Office Products", "slug": "office-products", "icon_name": "💼"},
            {"name": "Baby Products", "slug": "baby-products", "icon_name": "👶"},
            {"name": "Pet Products", "slug": "pet-products", "icon_name": "🐶"},
            {"name": "Medical Devices", "slug": "medical-devices", "icon_name": "🩺"}
        ]
        
    # Render Categories in a responsive 4-column grid
    cols_per_row = 4
    for i in range(0, len(categories), cols_per_row):
        row_cats = categories[i : i + cols_per_row]
        cols = st.columns(cols_per_row)
        for idx, cat in enumerate(row_cats):
            with cols[idx]:
                # Style button like a card using HTML block
                st.markdown(
                    f"""
                    <div style='background-color:#17112E; border:1px solid #2B1E4A; border-radius:12px; padding:15px; text-align:center; margin-bottom:10px;'>
                        <span style='font-size:2.5rem; display:block; margin-bottom:5px;'>{cat['icon_name']}</span>
                        <span style='font-weight:bold; color:white; display:block; min-height:35px;'>{cat['name']}</span>
                    </div>
                    """, 
                    unsafe_allow_html=True
                )
                if st.button("Select Category", key=f"btn_{cat['slug']}", use_container_width=True):
                    st.session_state["selected_category"] = cat["slug"]
                    st.switch_page("pages/2_Requirements.py")

elif nav_mode == "My Wishlist":
    st.markdown("<h1 style='color: #7C3AED;'>My Wishlist</h1>", unsafe_allow_html=True)
    st.markdown("Your saved products for quick lookup.")
    st.divider()
    
    with st.spinner("Loading wishlist..."):
        wishlist_items = api_client.get_wishlist()
        
    if not wishlist_items:
        st.info("Your wishlist is empty. Browse products and add them to save here!")
    else:
        for item in wishlist_items:
            prod = item["product"]
            col1, col2, col3 = st.columns([1, 4, 1.5])
            
            with col1:
                # Check for local assets
                st.image(prod["image_url"], width=100)
            with col2:
                st.subheader(prod["name"])
                st.markdown(f"**Brand**: {prod['brand']} | **Price**: `${prod['price']}` | ⭐ {prod['rating']}")
            with col3:
                if st.button("View Product Details", key=f"view_wish_{prod['id']}", use_container_width=True):
                    st.session_state["product_id"] = prod["id"]
                    st.switch_page("pages/4_ProductDetail.py")
                if st.button("❌ Remove", key=f"del_wish_{prod['id']}", use_container_width=True):
                    if api_client.remove_from_wishlist(prod["id"]):
                        st.success("Removed!")
                        st.rerun()

elif nav_mode == "Search History":
    st.markdown("<h1 style='color: #7C3AED;'>Search History</h1>", unsafe_allow_html=True)
    st.markdown("Review your past AI searches and recommendations.")
    st.divider()
    
    with st.spinner("Loading history..."):
        history = api_client.get_history()
        
    if not history:
        st.info("You haven't run any searches yet! Go to the home page and select a category to start.")
    else:
        for idx, query in enumerate(history):
            # Resolve category name
            cat_name = "Laptops" if query["category_id"] == 2 else "Product Category"
            brands_str = ", ".join(query["brands"]) if query["brands"] else "All Brands"
            
            with st.expander(f"🔍 {cat_name} Query ({query['created_at'][:10]}) - Budget: ${int(query['budget_min'])}-${int(query['budget_max'])}"):
                st.markdown(f"**Preferred Brands**: {brands_str}")
                st.markdown(f"**Key Specifications**: {query['specifications'] or 'None specified'}")
                st.markdown(f"**Other Preferences**: {query['other_preferences'] or 'None specified'}")
                
                st.divider()
                st.subheader("Top AI Results Saved:")
                
                results_cols = st.columns(min(len(query["ai_results"]), 5))
                for c_idx, res in enumerate(query["ai_results"][:5]):
                    prod = res["product"]
                    with results_cols[c_idx]:
                        st.markdown(f"**Rank #{res['rank']}**")
                        st.image(prod["image_url"], width=80)
                        st.caption(prod["name"])
                        st.caption(f"Score: `{res['match_score']}%` | Price: `${prod['price']}`")
                        if st.button("Details", key=f"hist_det_{res['id']}", use_container_width=True):
                            st.session_state["product_id"] = prod["id"]
                            st.switch_page("pages/4_ProductDetail.py")
