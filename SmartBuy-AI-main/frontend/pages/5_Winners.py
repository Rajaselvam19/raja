import streamlit as st
from styles import apply_styles
from utils import api_client, auth_helper

st.set_page_config(
    page_title="SmartBuy AI - Comparison Podium",
    page_icon="🏆",
    layout="wide"
)

apply_styles()

# Protect route
if not auth_helper.is_logged_in() or st.session_state["user"] is None:
    st.warning("Please login first.")
    st.switch_page("app.py")

if "compare_list" not in st.session_state or not st.session_state["compare_list"]:
    st.warning("Please select items to compare first.")
    st.switch_page("pages/3_Results.py")

compare_ids = st.session_state["compare_list"]

with st.spinner("Preparing comparison podium..."):
    # Fetch winner podium details
    podium_data = api_client.get_winners(compare_ids)

if not podium_data:
    st.error("Failed to load comparison data.")
    if st.button("Back to Recommendations"):
        st.switch_page("pages/3_Results.py")
    st.stop()

st.markdown("<h1 style='text-align: center; color: #7C3AED;'>🏆 Winner Comparison Podium</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #94A3B8; font-size: 1.1rem; margin-bottom: 30px;'>Our AI evaluation breakdown of your top selections</p>", unsafe_allow_html=True)
st.divider()

# Map podium data
winner_1 = next((item for item in podium_data if item["rank"] == 1), None)
winner_2 = next((item for item in podium_data if item["rank"] == 2), None)
winner_3 = next((item for item in podium_data if item["rank"] == 3), None)

# Render gold, silver, bronze columns (Silver left, Gold center, Bronze right)
col_silver, col_gold, col_bronze = st.columns(3)

# 2nd Place (Silver)
with col_silver:
    st.markdown("<div class='podium-col'>", unsafe_allow_html=True)
    if winner_2:
        st.markdown(
            f"""
            <div class="podium-container podium-silver">
                <span style="font-size: 3.5rem;">🥈</span>
                <h3 style="margin-top: 10px;">#2 {winner_2['brand']}</h3>
                <p style="color: #94A3B8; font-size: 0.95rem; font-weight: bold; height:45px; overflow:hidden;">{winner_2['name']}</p>
                <h4 style="color: #C0C0C0;">AI Match: {winner_2['match_score']}%</h4>
                <h3 style="color: white; margin-top:10px;">${winner_2['price']}</h3>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.image(winner_2["image_url"], use_container_width=True)
        if st.button("👁️ View #2 details", key=f"win_det_{winner_2['product_id']}", use_container_width=True):
            st.session_state["product_id"] = winner_2["product_id"]
            st.switch_page("pages/4_ProductDetail.py")
    else:
        st.markdown("<div style='text-align:center; padding: 50px; color:#475569;'>No 2nd Product Selected</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

# 1st Place (Gold)
with col_gold:
    st.markdown("<div class='podium-col'>", unsafe_allow_html=True)
    if winner_1:
        st.markdown(
            f"""
            <div class="podium-container podium-gold">
                <span style="font-size: 4.5rem;">🏆🥇</span>
                <h2 style="margin-top: 10px; color: #FFD700;">#1 {winner_1['brand']}</h2>
                <p style="color: #FFFFFF; font-size: 1.05rem; font-weight: bold; height:45px; overflow:hidden;">{winner_1['name']}</p>
                <h3 style="color: #FFD700;">AI Match: {winner_1['match_score']}%</h3>
                <h2 style="color: white; margin-top:10px;">${winner_1['price']}</h2>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.image(winner_1["image_url"], use_container_width=True)
        if st.button("👁️ View #1 details", key=f"win_det_{winner_1['product_id']}", use_container_width=True):
            st.session_state["product_id"] = winner_1["product_id"]
            st.switch_page("pages/4_ProductDetail.py")
    st.markdown("</div>", unsafe_allow_html=True)

# 3rd Place (Bronze)
with col_bronze:
    st.markdown("<div class='podium-col'>", unsafe_allow_html=True)
    if winner_3:
        st.markdown(
            f"""
            <div class="podium-container podium-bronze">
                <span style="font-size: 3rem;">🥉</span>
                <h3 style="margin-top: 10px;">#3 {winner_3['brand']}</h3>
                <p style="color: #94A3B8; font-size: 0.95rem; font-weight: bold; height:45px; overflow:hidden;">{winner_3['name']}</p>
                <h4 style="color: #CD7F32;">AI Match: {winner_3['match_score']}%</h4>
                <h3 style="color: white; margin-top:10px;">${winner_3['price']}</h3>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.image(winner_3["image_url"], use_container_width=True)
        if st.button("👁️ View #3 details", key=f"win_det_{winner_3['product_id']}", use_container_width=True):
            st.session_state["product_id"] = winner_3["product_id"]
            st.switch_page("pages/4_ProductDetail.py")
    else:
        st.markdown("<div style='text-align:center; padding: 50px; color:#475569;'>No 3rd Product Selected</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

st.divider()

# Detailed head-to-head comparison grid
st.markdown("### ⚖️ Head-to-Head Specification Matrix")

# Fetch full detail of each selected product to compare specs
detailed_products = []
for item in podium_data:
    p_detail = api_client.get_product(item["product_id"])
    if p_detail:
        # Add match score to detail dict
        p_detail["match_score"] = item["match_score"]
        detailed_products.append(p_detail)

if detailed_products:
    # Build a specs matrix
    # Columns: features, product 1, product 2, [product 3]
    cols_count = len(detailed_products) + 1
    matrix_cols = st.columns(cols_count)
    
    # 1. Title/Header Row
    with matrix_cols[0]:
        st.markdown("**Feature**")
    for idx, dp in enumerate(detailed_products):
        with matrix_cols[idx + 1]:
            st.markdown(f"**{dp['name']}**")
            
    st.divider()
    
    # 2. General Specs Comparison rows
    features = [
        ("Price", lambda x: f"${x['price']}"),
        ("AI Match Score", lambda x: f"{x['match_score']}%"),
        ("Customer Rating", lambda x: f"⭐ {x['rating']} ({x['review_count']} reviews)"),
        ("Brand", lambda x: x["brand"]),
        ("CPU", lambda x: x.get("specs", {}).get("CPU", "N/A")),
        ("RAM", lambda x: x.get("specs", {}).get("RAM", "N/A")),
        ("Storage", lambda x: x.get("specs", {}).get("Storage", "N/A")),
        ("Display", lambda x: x.get("specs", {}).get("Display", "N/A")),
        ("OS", lambda x: x.get("specs", {}).get("OS", "N/A")),
        ("Weight", lambda x: x.get("specs", {}).get("Weight", "N/A"))
    ]
    
    for f_label, f_getter in features:
        row_cols = st.columns(cols_count)
        with row_cols[0]:
            st.markdown(f"**{f_label}**")
        for idx, dp in enumerate(detailed_products):
            with row_cols[idx + 1]:
                st.markdown(f_getter(dp))
        st.divider()

st.divider()

# Navigation buttons
col_n1, col_n2, col_n3 = st.columns([1, 1, 1])
with col_n1:
    if st.button("⬅️ Back to Recommendations", use_container_width=True):
        st.switch_page("pages/3_Results.py")
with col_n2:
    if st.button("🔄 Start New Search", use_container_width=True):
        st.session_state["selected_category"] = None
        st.session_state["query_results"] = None
        st.switch_page("pages/1_Dashboard.py")
