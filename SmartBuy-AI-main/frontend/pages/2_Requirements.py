import streamlit as st
from styles import apply_styles
from utils import api_client, auth_helper

st.set_page_config(
    page_title="SmartBuy AI - Requirements",
    page_icon="📋",
    layout="wide"
)

apply_styles()

# Protect route
if not auth_helper.is_logged_in() or st.session_state["user"] is None:
    st.warning("Please login first.")
    st.switch_page("app.py")

if "selected_category" not in st.session_state or not st.session_state["selected_category"]:
    st.warning("Please select a category first.")
    st.switch_page("pages/1_Dashboard.py")

category = st.session_state["selected_category"]
user = st.session_state["user"]

# Display header
st.markdown(f"<h1 style='color: #7C3AED;'>Specify Your Requirements</h1>", unsafe_allow_html=True)
st.markdown(f"Define your specifications for the **{category.capitalize()}** category. Our AI agent team will parse options to find the best match.")
st.divider()

# Sidebar Navigation / Live Summary Panel
with st.sidebar:
    st.markdown("### 📋 Live Summary")
    st.markdown("Your selected requirements will show here:")
    st.divider()
    
    # Back to Dashboard
    if st.button("⬅️ Back to Categories", use_container_width=True):
        st.switch_page("pages/1_Dashboard.py")

# Create multi-step input form
with st.form("requirements_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("💰 Price & Brand")
        
        # Budget Slider
        budget_range = st.slider(
            "Select Budget Range ($)",
            min_value=200,
            max_value=2000,
            value=(400, 1200),
            step=50
        )
        
        # Brand Selection
        products = api_client.get_products(category=category)
        available_brands = sorted(list(set([p["brand"] for p in products])))
        selected_brands = st.multiselect(
            "Preferred Brands",
            options=available_brands,
            default=[]    
        )
    with col2:
        st.subheader("⚙️ Specifications & Details")
        
        # Technical specifications
        specs = st.text_area(
            "What specifications are you looking for?",
            placeholder="e.g. 16GB RAM, 512GB SSD, Intel Core i7, 120Hz display...",
            max_chars=300,
            help="Specify RAM, storage, processor, display, or graphics cards."
        )
        
        # Other preferences
        other_prefs = st.text_area(
            "Any other design/use case preferences?",
            placeholder="e.g. Long battery life, thinnest chassis, student discount, backlit keyboard, gaming look...",
            max_chars=300,
            help="Tell us how you intend to use the device or list physical preferences."
        )
        
    st.divider()
    
    # Form Submit Button
    submit_button = st.form_submit_button("Analyze & Find Best Products")
    
    if submit_button:
        with st.spinner("AI Agents analyzing products and user specs..."):
            budget_min, budget_max = budget_range
            
            # Call FastAPI analyze endpoint
            results = api_client.analyze_products(
                category=category,
                budget_min=float(budget_min),
                budget_max=float(budget_max),
                brands=selected_brands,
                specifications=specs,
                other_preferences=other_prefs
            )
            
            if results:
                st.session_state["query_results"] = results
                st.success("Analysis complete! Redirecting to results page...")
                st.switch_page("pages/3_Results.py")
            else:
                st.error("No matches found. Try widening your budget or clearing brand selections.")
