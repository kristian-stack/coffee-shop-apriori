import streamlit as st

PRIMARY_MAROON = "#7B241C"
DARK_MAROON = "#4A1518"
LIGHT_CREAM = "#FAF3E7"
CARD_CREAM = "#FFF8F0"
BORDER_CREAM = "#E6D5C3"
GOLD_ACCENT = "#C9A24B"
TEXT_DARK = "#2C1810"
TEXT_MUTED = "#6E5D53"

def apply_custom_css():
    css = f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Poppins', sans-serif;
        color: {TEXT_DARK};
    }}

    /* Main background */
    .stApp {{
        background-color: {LIGHT_CREAM};
    }}

    /* Sidebar background and text */
    [data-testid="stSidebar"] {{
        background-color: {DARK_MAROON} !important;
        background-image: linear-gradient(180deg, {DARK_MAROON} 0%, #360E11 100%) !important;
    }}
    
    [data-testid="stSidebar"] *, [data-testid="stSidebar"] p, [data-testid="stSidebar"] span, [data-testid="stSidebar"] label {{
        color: #FDFBF7 !important;
    }}
    
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {{
        color: {GOLD_ACCENT} !important;
        font-weight: 600;
    }}
    
    [data-testid="stSidebar"] .stSelectbox label, [data-testid="stSidebar"] .stSlider label {{
        color: {GOLD_ACCENT} !important;
        font-weight: 500;
    }}

    /* Header styling */
    .header-title {{
        background: linear-gradient(135deg, {PRIMARY_MAROON} 0%, {DARK_MAROON} 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
        font-size: 2.2rem;
        margin-bottom: 0.2rem;
        padding-bottom: 0.5rem;
    }}
    
    .header-subtitle {{
        color: {TEXT_MUTED};
        font-size: 1.05rem;
        margin-bottom: 1.5rem;
        font-weight: 400;
    }}

    /* Metric Card Styling */
    .metric-card {{
        background-color: {CARD_CREAM};
        border: 1px solid {BORDER_CREAM};
        border-left: 5px solid {PRIMARY_MAROON};
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        box-shadow: 0 4px 12px rgba(123, 36, 28, 0.06);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        margin-bottom: 1rem;
    }}
    
    .metric-card:hover {{
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(123, 36, 28, 0.12);
    }}

    .metric-label {{
        font-size: 0.88rem;
        color: {TEXT_MUTED};
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}

    .metric-value {{
        font-size: 2.1rem;
        font-weight: 700;
        color: {PRIMARY_MAROON};
        margin: 0.2rem 0;
    }}

    .metric-desc {{
        font-size: 0.8rem;
        color: {TEXT_MUTED};
    }}

    /* Recommendation Card Styling */
    .recommendation-card {{
        background: {CARD_CREAM};
        border: 1px solid {BORDER_CREAM};
        border-radius: 16px;
        padding: 1.5rem;
        margin-bottom: 1.2rem;
        box-shadow: 0 4px 15px rgba(74, 21, 24, 0.05);
        border-top: 4px solid {GOLD_ACCENT};
        position: relative;
    }}

    .recommendation-header {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 0.8rem;
        border-bottom: 1px dashed {BORDER_CREAM};
        padding-bottom: 0.6rem;
    }}

    .recommendation-title {{
        font-size: 1.15rem;
        font-weight: 600;
        color: {DARK_MAROON};
    }}

    .badge-container {{
        display: flex;
        gap: 0.5rem;
    }}

    .badge-lift {{
        background-color: {PRIMARY_MAROON};
        color: #FFFFFF;
        padding: 0.25rem 0.65rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }}

    .badge-conf {{
        background-color: {GOLD_ACCENT};
        color: {DARK_MAROON};
        padding: 0.25rem 0.65rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
    }}

    .badge-supp {{
        background-color: #E8D8C8;
        color: {DARK_MAROON};
        padding: 0.25rem 0.65rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 500;
    }}

    .rule-formula {{
        background-color: #F7EFE5;
        border-radius: 10px;
        padding: 0.9rem 1.1rem;
        margin: 0.8rem 0;
        font-size: 1rem;
        color: {DARK_MAROON};
        border-left: 4px solid {PRIMARY_MAROON};
    }}

    .rule-natural {{
        color: {TEXT_DARK};
        font-size: 0.95rem;
        line-height: 1.5;
    }}

    /* Custom Section Box */
    .section-box {{
        background-color: #FFFFFF;
        border: 1px solid {BORDER_CREAM};
        border-radius: 14px;
        padding: 1.5rem;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 10px rgba(0,0,0,0.03);
    }}

    .section-title {{
        font-size: 1.3rem;
        font-weight: 600;
        color: {PRIMARY_MAROON};
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }}

    /* Buttons Styling */
    .stButton>button {{
        background-color: {PRIMARY_MAROON} !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
        border: none !important;
        font-weight: 500 !important;
        padding: 0.5rem 1.2rem !important;
        transition: all 0.2s ease !important;
    }}

    .stButton>button:hover {{
        background-color: {DARK_MAROON} !important;
        box-shadow: 0 4px 12px rgba(123, 36, 28, 0.3) !important;
        transform: translateY(-1px) !important;
    }}

    /* Download button */
    .stDownloadButton>button {{
        background-color: {GOLD_ACCENT} !important;
        color: {DARK_MAROON} !important;
        border-radius: 8px !important;
        border: none !important;
        font-weight: 600 !important;
        padding: 0.5rem 1.2rem !important;
    }}
    
    .stDownloadButton>button:hover {{
        background-color: #B38E3C !important;
        color: #FFFFFF !important;
    }}

    /* Expanders */
    .stExpander {{
        background-color: {CARD_CREAM} !important;
        border: 1px solid {BORDER_CREAM} !important;
        border-radius: 10px !important;
    }}

    /* Tables headers */
    [data-testid="stTable"] th, [data-testid="stDataFrame"] th {{
        background-color: {PRIMARY_MAROON} !important;
        color: #FFFFFF !important;
    }}

    /* Custom divider line */
    .custom-divider {{
        height: 2px;
        background: linear-gradient(90deg, {PRIMARY_MAROON} 0%, {GOLD_ACCENT} 50%, transparent 100%);
        margin: 1.5rem 0;
        border-radius: 2px;
    }}

    /* Badge highlight tag */
    .tag-accent {{
        background-color: {PRIMARY_MAROON};
        color: white;
        padding: 2px 8px;
        border-radius: 6px;
        font-size: 0.85rem;
        font-weight: 600;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
