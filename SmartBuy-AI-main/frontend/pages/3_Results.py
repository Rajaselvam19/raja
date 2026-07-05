import streamlit as st
from styles import apply_styles, get_ai_badge_html
from utils import api_client, auth_helper

st.set_page_config(
    page_title="SmartBuy AI - Recommendations",
    page_icon="⚖️",
    layout="wide"
)

apply_styles()

# Protect route
if not auth_helper.is_logged_in() or st.session_state["user"] is None:
    st.warning("Please login first.")
    st.switch_page("app.py")

if "query_results" not in st.session_state or not st.session_state["query_results"]:
    st.warning("No search results found. Please run a requirements search first.")
    st.switch_page("pages/1_Dashboard.py")

results = st.session_state["query_results"]

# Header
st.markdown("<h1 style='color: #7C3AED;'>Your AI Recommendations</h1>", unsafe_allow_html=True)
st.markdown("We've evaluated the database options based on your criteria. Here are your top matches:")
st.divider()

# Reset compare list on page load
st.session_state["compare_list"] = []

# Grid of 5 products (or number of results returned)
num_results = len(results)
columns = st.columns(5)  # Render up to 5 columns

for idx, res in enumerate(results[:5]):
    prod = res["product"]
    # Check if the query results has reasoning nested
    reasoning = res["ai_analysis"].get("reasoning", "") if res["ai_analysis"] else ""
    
    with columns[idx]:
        # Wrap product in custom card container
        st.markdown(
            f"""
            <div style='background-color:#17112E; border:1px solid #2B1E4A; border-radius:12px; padding:12px; margin-bottom:12px; text-align:center;'>
                <h4 style='margin-bottom:8px; font-size:1.1rem; height:45px; overflow:hidden;'>{prod['name']}</h4>
            </div>
            """,
            unsafe_allow_html=True
        )
        
        # Product Image (Local Asset)
        st.image(prod["image_url"], use_container_width=True)
        
        # Product rating and brand
        st.markdown(f"⭐ {prod['rating']} | **{prod['brand']}**")
        
        # Price rendering with discount strikethrough if original price exists
        if prod["original_price"] and prod["original_price"] > prod["price"]:
            st.markdown(
                f"""
                <div style='font-size:1.1rem; font-weight:bold; color:white;'>
                    ${prod['price']} <span class='original-price'>${prod['original_price']}</span>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(f"**Price**: ${prod['price']}")
            
        # Match Score Badge
        st.markdown(get_ai_badge_html(res["match_score"]), unsafe_allow_html=True)
        
        # Truncate reasoning text for card view
        truncated_reason = reasoning[:75] + "..." if len(reasoning) > 75 else reasoning
        st.markdown(f"<p style='font-size:0.82rem; color:#94A3B8; height:60px; overflow:hidden;'>{truncated_reason}</p>", unsafe_allow_html=True)
        
        st.divider()
        
        # Detail view navigation button
        if st.button("👁️ Details", key=f"btn_details_{prod['id']}", use_container_width=True):
            st.session_state["product_id"] = prod["id"]
            st.switch_page("pages/4_ProductDetail.py")
            
        # Comparison Checkbox
        is_compare = st.checkbox("Compare", key=f"chk_comp_{prod['id']}")
        if is_compare:
            if prod["id"] not in st.session_state["compare_list"]:
                st.session_state["compare_list"].append(prod["id"])
                
st.divider()

# Footer operations (Compare and New Search buttons)
col_foot1, col_foot2, col_foot3 = st.columns([1, 1, 1])

with col_foot1:
    if st.button("🔄 Start New Search", use_container_width=True):
        st.session_state["selected_category"] = None
        st.session_state["query_results"] = None
        st.switch_page("pages/1_Dashboard.py")
        
with col_foot2:
    if st.button("🏆 Compare Top 3 on Podium", use_container_width=True):
        selected_count = len(st.session_state["compare_list"])
        if selected_count < 2 or selected_count > 3:
            st.error("Please select exactly 2 or 3 products to compare.")
        else:
            st.switch_page("pages/5_Winners.py")
            
with col_foot3:
    st.info("Check boxes under products above to compare them side-by-side on the Winners Podium.")
