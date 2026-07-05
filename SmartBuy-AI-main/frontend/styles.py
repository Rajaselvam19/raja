import streamlit as st

DARK_THEME_CSS = """
<style>
/* Global layout and background color */
.stApp {
    background-color: #0F0B1E !important;
    color: #E2E8F0 !important;
}

/* Header customization */
h1, h2, h3, h4, h5, h6 {
    color: #FFFFFF !important;
    font-family: 'Outfit', 'Inter', sans-serif !important;
}

/* Sidebar styling for custom panel */
[data-testid="stSidebar"] {
    background-color: #150F2B !important;
    border-right: 1px solid #2B1E4A !important;
}
[data-testid="stSidebar"] .stMarkdown {
    color: #E2E8F0;
}

/* Custom interactive Category Cards */
.category-card {
    background: #17112E;
    border: 1px solid #2B1E4A;
    border-radius: 14px;
    padding: 20px 10px;
    text-align: center;
    transition: all 0.25s ease-in-out;
    height: 140px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}
.category-card:hover {
    transform: translateY(-6px);
    border-color: #7C3AED;
    background: #1E173B;
    box-shadow: 0 8px 25px rgba(124, 58, 237, 0.4);
}
.category-icon {
    font-size: 2.5rem;
    margin-bottom: 10px;
    line-height: 1;
}
.category-name {
    font-size: 0.9rem;
    font-weight: 600;
    color: #FFFFFF;
    line-height: 1.2;
}

/* Custom Product Cards */
.product-card {
    background: #17112E;
    border: 1px solid #2B1E4A;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 16px;
    transition: all 0.2s ease-in-out;
    box-shadow: 0 4px 10px rgba(0,0,0,0.15);
}
.product-card:hover {
    border-color: #7C3AED;
    box-shadow: 0 4px 20px rgba(124, 58, 237, 0.25);
    transform: translateY(-2px);
}

/* Color-coded badges for AI scoring */
.ai-badge {
    display: inline-block;
    padding: 5px 12px;
    border-radius: 20px;
    font-weight: 700;
    font-size: 0.8rem;
    text-align: center;
    letter-spacing: 0.5px;
    margin-bottom: 10px;
}
.ai-badge-high {
    background-color: rgba(16, 185, 129, 0.12);
    color: #10B981;
    border: 1px solid rgba(16, 185, 129, 0.4);
}
.ai-badge-medium {
    background-color: rgba(245, 158, 11, 0.12);
    color: #F59E0B;
    border: 1px solid rgba(245, 158, 11, 0.4);
}
.ai-badge-low {
    background-color: rgba(239, 68, 68, 0.12);
    color: #EF4444;
    border: 1px solid rgba(239, 68, 68, 0.4);
}

/* 5-Agent Visual breakdown components */
.agent-container {
    background: #17112E;
    border-radius: 12px;
    padding: 16px;
    margin-bottom: 15px;
    border-top: 6px solid #7C3AED;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}
.agent-product { border-top-color: #10B981; }
.agent-review { border-top-color: #3B82F6; }
.agent-price { border-top-color: #8B5CF6; }
.agent-recommendation { border-top-color: #F59E0B; }
.agent-decision { border-top-color: #14B8A6; }

.agent-title {
    font-weight: 700;
    font-size: 1.1rem;
    margin-bottom: 12px;
    color: #FFFFFF;
    border-bottom: 1px solid #2B1E4A;
    padding-bottom: 6px;
}

/* Product Comparison Podium layout container overrides */
.podium-col {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-end;
}
.podium-container {
    background: #17112E;
    border: 1px solid #2B1E4A;
    border-radius: 16px;
    padding: 24px;
    text-align: center;
    width: 100%;
    margin-top: 15px;
    box-shadow: 0 6px 15px rgba(0,0,0,0.2);
}
.podium-gold {
    border: 2px solid #FFD700;
    box-shadow: 0 0 25px rgba(255, 215, 0, 0.2);
    transform: scale(1.03);
}
.podium-silver {
    border: 1.5px solid #C0C0C0;
}
.podium-bronze {
    border: 1.5px solid #CD7F32;
}

/* Form block style adjustments */
div[data-testid="stForm"] {
    background: #17112E !important;
    border: 1px solid #2B1E4A !important;
    border-radius: 18px !important;
    padding: 25px !important;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}

/* General button overrides */
.stButton button {
    border-radius: 8px !important;
    background-color: #7C3AED !important;
    color: #FFFFFF !important;
    border: none !important;
    font-weight: 600 !important;
    padding: 8px 20px !important;
    transition: all 0.2s ease !important;
}
.stButton button:hover {
    background-color: #6D28D9 !important;
    box-shadow: 0 0 15px rgba(124, 58, 237, 0.4) !important;
    transform: translateY(-1px);
}

/* Styling subheader prices */
.original-price {
    text-decoration: line-through;
    color: #94A3B8;
    font-size: 0.9rem;
    margin-left: 8px;
}
.discount-text {
    color: #10B981;
    font-size: 0.9rem;
    font-weight: 600;
    margin-left: 8px;
}

/* Custom Scrollbars */
::-webkit-scrollbar {
    width: 8px;
}
::-webkit-scrollbar-track {
    background: #0F0B1E;
}
::-webkit-scrollbar-thumb {
    background: #2B1E4A;
    border-radius: 10px;
}
::-webkit-scrollbar-thumb:hover {
    background: #7C3AED;
}
</style>
"""

def apply_styles():
    st.markdown(DARK_THEME_CSS, unsafe_allow_html=True)

def get_ai_badge_html(score: int) -> str:
    if score >= 85:
        badge_class = "ai-badge-high"
    elif score >= 70:
        badge_class = "ai-badge-medium"
    else:
        badge_class = "ai-badge-low"
    return f'<div class="ai-badge {badge_class}">AI Match: {score}%</div>'
