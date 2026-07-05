import streamlit as st
import pandas as pd
import numpy as np
from styles import apply_styles
from utils import api_client, auth_helper

st.set_page_config(
    page_title="SmartBuy AI - Product Detail",
    page_icon="🔍",
    layout="wide"
)

apply_styles()

# Protect route
if not auth_helper.is_logged_in() or st.session_state["user"] is None:
    st.warning("Please login first.")
    st.switch_page("app.py")

if "product_id" not in st.session_state or not st.session_state["product_id"]:
    st.warning("No product selected. Redirecting to dashboard.")
    st.switch_page("pages/1_Dashboard.py")

product_id = st.session_state["product_id"]

# Fetch product detail
with st.spinner("Fetching product details..."):
    product = api_client.get_product(product_id)

if not product:
    st.error("Failed to load product. Please try again.")
    if st.button("Back to Categories"):
        st.switch_page("pages/1_Dashboard.py")
    st.stop()

# Sidebar controls
with st.sidebar:
    st.markdown("### 🧭 Navigation")
    
    if st.button("⬅️ Recommendations", use_container_width=True):
        st.switch_page("pages/3_Results.py")
        
    if st.button("💻 Search Dashboard", use_container_width=True):
        st.switch_page("pages/1_Dashboard.py")
        
    st.divider()
    st.markdown("### ❤️ Wishlist")
    
    # Check if currently in wishlist
    wishlist = api_client.get_wishlist()
    in_wishlist = any(item["product_id"] == product_id for item in wishlist)
    
    if in_wishlist:
        if st.button("💔 Remove from Wishlist", use_container_width=True):
            if api_client.remove_from_wishlist(product_id):
                st.success("Removed from wishlist!")
                st.rerun()
    else:
        if st.button("❤️ Save to Wishlist", use_container_width=True):
            if api_client.add_to_wishlist(product_id):
                st.success("Added to wishlist!")
                st.rerun()

# Layout title details
col_title, col_img = st.columns([2, 1])

with col_title:
    st.title(product["name"])
    st.subheader(f"Brand: {product['brand']}")
    
    # Price line
    if product["original_price"] and product["original_price"] > product["price"]:
        st.markdown(
            f"""
            <h3 style='color: white;'>
                ${product['price']} 
                <span class='original-price'>${product['original_price']}</span> 
                <span class='discount-text'>({product['discount_percent']}% Off)</span>
            </h3>
            """,
            unsafe_allow_html=True
        )
    else:
        st.markdown(f"<h3>Price: ${product['price']}</h3>", unsafe_allow_html=True)
        
    st.markdown(f"⭐ **{product['rating']}** ({product['review_count']} reviews) | **Availability**: {'In Stock' if product['availability'] else 'Out of Stock'}")

with col_img:
    st.image(product["image_url"], width=250)

st.divider()

# Create tabs
tabs = st.tabs(["🧠 AI Analysis", "📋 Specifications", "💬 Customer Reviews", "📈 Price History", "🔄 Similar Products"])

with tabs[0]:
    # AI Analysis Tab
    st.subheader("🤖 5-Agent Product Evaluation Report")
    
    # Load deep analysis
    with st.spinner("AI Agents conducting deep review and price analysis..."):
        analysis = api_client.deep_analyze_product(product_id)
        
    if not analysis:
        st.error("Could not generate AI Analysis reports.")
    else:
        cols = st.columns(5)
        
        # 1. Product Agent (Green)
        with cols[0]:
            st.markdown(
                """
                <div class="agent-container agent-product">
                    <div class="agent-title">🟢 Product Agent</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            pa = analysis.get("product_agent", {})
            st.markdown("**Pros**:")
            for p in pa.get("pros", []):
                st.markdown(f"- ✅ {p}")
            st.markdown("**Cons**:")
            for c in pa.get("cons", []):
                st.markdown(f"- ❌ {c}")
                
        # 2. Review Agent (Blue)
        with cols[1]:
            st.markdown(
                """
                <div class="agent-container agent-review">
                    <div class="agent-title">🔵 Review Agent</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            ra = analysis.get("review_agent", {})
            st.metric("Customer Rating", f"{ra.get('overall_rating', product['rating'])}/5")
            st.markdown(f"**👍 Positive**: {ra.get('positive_pct', 80)}%")
            st.markdown(f"**👎 Negative**: {ra.get('negative_pct', 20)}%")
            st.markdown(f"*Consensus:* {ra.get('summary', '')}")
            
        # 3. Price Agent (Purple)
        with cols[2]:
            st.markdown(
                """
                <div class="agent-container agent-price">
                    <div class="agent-title">🟣 Price Agent</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            pr_a = analysis.get("price_agent", {})
            st.metric("Lowest Hist Price", f"${pr_a.get('lowest_price', product['price'])}")
            st.markdown(f"**Trend**: `{pr_a.get('trend', 'steady').capitalize()}`")
            st.markdown(f"**Worth Buying**: {'Yes' if pr_a.get('worth_buying', True) else 'Wait for discount'}")
            st.markdown(f"*Context:* {pr_a.get('note', '')}")
            
        # 4. Recommendation Agent (Orange)
        with cols[3]:
            st.markdown(
                """
                <div class="agent-container agent-recommendation">
                    <div class="agent-title">🟡 Recommender</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            re_a = analysis.get("recommendation_agent", {})
            st.markdown(f"*{re_a.get('why_this_product', '')}*")
            st.markdown("**Ideal For**:")
            for who in re_a.get("who_should_buy", []):
                st.markdown(f"- 👤 {who}")
            st.markdown("**Alternatives**:")
            for alt in re_a.get("alternatives", []):
                st.markdown(f"- 💻 {alt}")
                
        # 5. Decision Agent (Teal)
        with cols[4]:
            st.markdown(
                """
                <div class="agent-container agent-decision">
                    <div class="agent-title">🟢 Decision Agent</div>
                </div>
                """,
                unsafe_allow_html=True
            )
            da = analysis.get("decision_agent", {})
            st.metric("Decision Score", f"{da.get('final_score', 85)}%")
            st.markdown(f"**Verdict**: `{da.get('verdict', 'Buy Now').upper()}`")
            st.markdown(f"**Conviction**: {da.get('confidence_pct', 90)}%")
            
            st.divider()
            # BUY NOW Link Button
            amazon_link = product.get("amazon_link", "https://amazon.com")
            st.link_button("🛍️ BUY NOW", url=amazon_link, use_container_width=True)

with tabs[1]:
    # Specifications Tab
    st.subheader("📋 Product Specifications")
    specs = product.get("specs", {})
    if not specs:
        st.info("No specifications recorded for this product.")
    else:
        # Render a neat key-value markdown table
        spec_table = "| Specification | Detail |\n| :--- | :--- |\n"
        for key, val in specs.items():
            spec_table += f"| **{key}** | {val} |\n"
        st.markdown(spec_table)

with tabs[2]:
    # Customer Reviews Tab
    st.subheader("💬 Review Breakdown")
    reviews = product.get("reviews", [])
    
    if not reviews:
        st.info("No customer reviews recorded yet.")
    else:
        for idx, rev in enumerate(reviews):
            st.markdown(f"#### Reviewer #{idx + 1} — ⭐ {rev['rating']}/5")
            st.markdown(f"**Sentiment**: {rev['positive_percent']}% Positive, {rev['negative_percent']}% Negative")
            
            c_pro, c_con = st.columns(2)
            with c_pro:
                st.markdown("**Pros noted:**")
                for p in rev.get("pros", []):
                    st.markdown(f"- ✅ {p}")
            with c_con:
                st.markdown("**Cons noted:**")
                for c in rev.get("cons", []):
                    st.markdown(f"- ❌ {c}")
            st.divider()

with tabs[3]:
    # Price History Tab
    st.subheader("📈 6-Month Price Fluctuations")
    
    # Generate mock price history data points
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    current_price = product["price"]
    msrp = product["original_price"] or (current_price * 1.15)
    
    # Heuristic fluctuation
    prices = [
        round(msrp, 2),
        round(msrp * 0.95, 2),
        round(msrp, 2),
        round(current_price * 1.05, 2),
        round(current_price, 2),
        round(current_price, 2)
    ]
    
    df = pd.DataFrame({
        'Month': months,
        'Price ($)': prices
    })
    df = df.set_index('Month')
    
    st.line_chart(df)
    st.caption("This chart displays mock pricing histories constructed based on MSRP and active discount ranges.")

with tabs[4]:
    # Similar Products Tab
    st.subheader("🔄 Similar Products in Price Bracket")
    
    similar_prods = api_client.get_similar_products(product_id)
    if not similar_prods:
        st.info("No similar products found.")
    else:
        sim_cols = st.columns(len(similar_prods))
        for idx, sim in enumerate(similar_prods):
            with sim_cols[idx]:
                st.markdown(
                    f"""
                    <div style='background-color:#17112E; border:1px solid #2B1E4A; border-radius:12px; padding:10px; text-align:center;'>
                        <h5 style='height:40px; overflow:hidden;'>{sim['name']}</h5>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
                st.image(sim["image_url"], use_container_width=True)
                st.markdown(f"⭐ {sim['rating']} | Price: `${sim['price']}`")
                
                # Button to inspect this similar product
                if st.button("Details", key=f"sim_btn_{sim['id']}", use_container_width=True):
                    st.session_state["product_id"] = sim["id"]
                    st.rerun()
