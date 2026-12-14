import streamlit as st


AREA_CARDS = [
    ("◈", "Healthcare policies", "Coverage, eligibility & privacy"),
    ("✳", "Medicine catalogue", "Products, forms & availability"),
    ("↗", "Shipment procedures", "Dispatch, tracking & exceptions"),
    ("▤", "Order management", "Changes, returns & status"),
    ("⌑", "Customer documentation", "Required forms & records"),
    ("⚙", "Operational SOPs", "Workflows, handoffs & escalation"),
]


def render_styles() -> None:
    st.markdown(
        """
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');
:root { --ink:#173339; --muted:#718286; --teal:#087e78; --line:#e5eeeb; --paper:#f6f8f6; }
.stApp { background:var(--paper); color:var(--ink); font-family:'DM Sans',sans-serif; }
.block-container { max-width:1320px; padding:1.4rem 2.7rem 3rem; }
h1,h2,h3 { font-family:'Manrope',sans-serif!important; color:var(--ink)!important; letter-spacing:-.035em; }
.topbar { display:flex; align-items:center; justify-content:space-between; padding:0 0 1.15rem; border-bottom:1px solid var(--line); margin-bottom:2rem; }
.brand { font:800 20px Manrope,sans-serif; letter-spacing:-.06em; color:var(--ink); }
.brand span { color:var(--teal); }
.status { border:1px solid #d4ebe3; background:#eaf5f0; color:#24745f; padding:7px 12px; border-radius:20px; font-size:12px; font-weight:600; }
.eyebrow { color:var(--teal); font-size:11px; text-transform:uppercase; letter-spacing:.16em; font-weight:700; margin-bottom:.55rem; }
.hero { padding:1rem 0 1.4rem; }
.hero h1 { font-size:clamp(34px,4vw,48px); line-height:1.08; margin:0 0 .7rem; }
.hero p { color:var(--muted); font-size:16px; max-width:650px; line-height:1.7; }
.area-card { height:100%; min-height:112px; background:#fff; border:1px solid var(--line); border-radius:14px; padding:17px 17px 15px; }
.area-icon { font-size:19px; margin-bottom:9px; }
.area-title { font-weight:700; font-size:13px; color:var(--ink); }
.area-desc { margin-top:4px; color:var(--muted); font-size:11px; line-height:1.4; }
.section-label { font:700 19px Manrope,sans-serif; letter-spacing:-.025em; margin:1.8rem 0 .9rem; }
div[data-testid="stChatMessage"] { background:#fff; border:1px solid var(--line); border-radius:15px; }
div[data-testid="stChatInput"] { border-color:#cddbd6!important; border-radius:14px!important; }
div[data-testid="stSidebar"] { background:#fff; border-right:1px solid var(--line); }
div[data-testid="stSidebar"] h1,div[data-testid="stSidebar"] h2,div[data-testid="stSidebar"] h3 { font-size:18px; }
div[data-testid="stMetric"] { background:#fff; border:1px solid var(--line); border-radius:12px; padding:14px; }
.stButton button[kind="primary"] { background:var(--teal); border-color:var(--teal); }
</style>
""",
        unsafe_allow_html=True,
    )


def render_topbar() -> None:
    st.markdown(
        '<div class="topbar"><div class="brand">care<span>ops</span> '
        '<span style="color:#8da29e;font-weight:500;font-size:12px;letter-spacing:0">'
        '/ knowledge assistant</span></div><div class="status">✳ &nbsp; Operations knowledge</div></div>',
        unsafe_allow_html=True,
    )


def render_hero() -> None:
    st.markdown(
        '<div class="hero"><div class="eyebrow">Healthcare knowledge & operations</div>'
        '<h1>Answers for the work<br>that keeps care moving.</h1>'
        '<p>Ask about policies, medicines, shipments, orders, customer documents, and '
        'operational procedures. Answers are grounded in your team’s indexed documents.</p></div>',
        unsafe_allow_html=True,
    )


def render_area_cards() -> None:
    cols = st.columns(len(AREA_CARDS))
    for col, (icon, title, desc) in zip(cols, AREA_CARDS):
        col.markdown(
            f'<div class="area-card"><div class="area-icon">{icon}</div>'
            f'<div class="area-title">{title}</div><div class="area-desc">{desc}</div></div>',
            unsafe_allow_html=True,
        )


def render_chat_section_label() -> None:
    st.markdown('<div class="section-label">Ask CareOps</div>', unsafe_allow_html=True)
