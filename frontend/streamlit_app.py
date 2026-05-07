import streamlit as st
import requests
import plotly.graph_objects as go

# ─────────────────────────────────────────────
# Page config  (MUST be first Streamlit call)
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="YouTube Sentiment Analyzer",
    page_icon="🎬",
    layout="wide",
)

# ─────────────────────────────────────────────
# Minimal CSS  – only safe, proven overrides
# ─────────────────────────────────────────────
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');

    /* ── Font ── */
    html, body, [class*="css"], * { font-family: 'Inter', sans-serif; }

    /* ── Dark background ── */
    .stApp { background: #0d1117 !important; }

    /* ── Global text color (white on dark) ── */
    html, body, .stApp,
    .stMarkdown, .stMarkdown p, .stMarkdown span,
    .stText, .element-container,
    label, li,
    [data-testid="stMarkdownContainer"],
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] span,
    [class*="stSubheader"],
    [class*="css"] {
        color: #e6edf3 !important;
    }

    /* ── Subheaders & headings ── */
    .stApp h2, .stApp h3, .stApp h4 { color: #e6edf3 !important; }

    /* ── Header gradient title ── */
    .gradient-title {
        margin: 0.2rem 0 0 !important;
        font-size: 2.6rem !important;
        font-weight: 800 !important;
        color: #ff0080 !important;
        -webkit-text-fill-color: #ff0080 !important;
    }

    /* ── Header subtitle ── */
    .header-subtitle {
        color: #8b949e !important;
        -webkit-text-fill-color: #8b949e !important;
        margin-top: 0.4rem;
        font-size: 1.05rem;
    }

    /* ── styled text-input ── */
    div[data-testid="stTextInput"] input {
        background-color: #161b22 !important;
        color: #e6edf3 !important;
        border: 1px solid #30363d !important;
        border-radius: 8px !important;
        font-size: 1rem !important;
        padding: 10px 14px !important;
    }
    div[data-testid="stTextInput"] label {
        color: #e6edf3 !important;
    }

    /* ── Primary button ── */
    div[data-testid="stButton"] > button {
        background: linear-gradient(90deg, #7928ca, #ff0080) !important;
        color: #fff !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 700 !important;
        font-size: 1rem !important;
        padding: 10px 28px !important;
        width: 100%;
        transition: opacity .2s;
    }
    div[data-testid="stButton"] > button:hover { opacity: 0.85 !important; }

    /* ── Metric cards ── */
    div[data-testid="metric-container"] {
        background: #161b22 !important;
        border: 1px solid #30363d !important;
        border-radius: 12px !important;
        padding: 16px 20px !important;
    }
    div[data-testid="metric-container"] label {
        color: #8b949e !important;
    }
    div[data-testid="stMetricValue"],
    div[data-testid="stMetricValue"] > div {
        font-size: 2rem !important;
        font-weight: 800 !important;
        color: #e6edf3 !important;
    }
    div[data-testid="stMetricLabel"],
    div[data-testid="stMetricLabel"] p {
        color: #8b949e !important;
    }

    /* ── Spinner text ── */
    .stSpinner p { color: #e6edf3 !important; }

    /* ── Error / info boxes ── */
    .stAlert p { color: #e6edf3 !important; }

    .stSlider label { color: #8b949e !important; }
    div[data-testid="stSlider"] [data-testid="stMarkdownContainer"] p {
        color: #8b949e !important;
        font-size: 0.85rem !important;
    }

    /* ── Number Input ── */
    div[data-testid="stNumberInput"] input {
        background-color: #161b22 !important;
        color: #e6edf3 !important;
        border: 1px solid #30363d !important;
        border-radius: 8px !important;
    }
    div[data-testid="stNumberInput"] label { color: #8b949e !important; }
    .stCaption { color: #8b949e !important; font-size: 0.75rem !important; }

    /* ── Horizontal rule ── */
    hr { border-color: #21262d !important; }

    /* ── Hide streamlit branding ── */
    #MainMenu, footer, header { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ─────────────────────────────────────────────
# Header
# ─────────────────────────────────────────────
st.markdown(
    """
    <div style="text-align:center; padding: 2rem 0 1rem;">
        <span style="font-size:3rem;">🎬</span>
        <h1 class="gradient-title">YouTube Sentiment Analyzer</h1>
        <p class="header-subtitle">
            Discover the emotional pulse of any YouTube video — powered by NLP.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

# ─────────────────────────────────────────────
# Input row
# ─────────────────────────────────────────────
col_url, col_limit, col_btn = st.columns([4, 1.2, 0.8])
with col_url:
    video_url = st.text_input(
        label="YouTube Video URL",
        placeholder="https://www.youtube.com/watch?v=...",
        label_visibility="collapsed",
    )
with col_limit:
    max_comments = st.number_input(
        "Max Comments",
        min_value=10,
        max_value=1000,
        value=100,
        step=50,
        label_visibility="collapsed"
    )
    st.caption("Max Comments")
with col_btn:
    st.write("")   # vertical alignment nudge
    analyze = st.button("🔍  Analyze")

st.markdown("---")

# ─────────────────────────────────────────────
# Analysis
# ─────────────────────────────────────────────
if analyze:
    if not video_url.strip():
        st.error("⚠️  Please enter a YouTube video URL.")
        st.stop()

    with st.spinner("Fetching and analyzing comments…"):
        try:
            resp = requests.get(
                "http://127.0.0.1:8000/analyze/",
                params={"url": video_url, "limit": max_comments},
                timeout=120,
            )
        except requests.exceptions.ConnectionError:
            st.error("❌  Cannot reach the API. Make sure the FastAPI server is running on port 8000.")
            st.stop()
        except Exception as exc:
            st.error(f"❌  Unexpected error: {exc}")
            st.stop()

    if resp.status_code != 200:
        st.error(f"❌  API returned status {resp.status_code}")
        st.stop()

    data = resp.json()
    if "error" in data:
        st.error(f"❌  {data['error']}")
        st.stop()

    total   = data["total_comments"]
    pos     = data["positive"]
    neg     = data["negative"]
    neu     = data["neutral"]
    pos_pct = data.get("positive_percentage", 0)
    neg_pct = data.get("negative_percentage", 0)
    neu_pct = data.get("neutral_percentage", 0)

    # ── Metric cards ──────────────────────────
    st.subheader("📊 Summary")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("💬 Total Comments", total)
    m2.metric("😊 Positive",       f"{pos}  ({pos_pct:.1f}%)")
    m3.metric("😠 Negative",       f"{neg}  ({neg_pct:.1f}%)")
    m4.metric("😐 Neutral",        f"{neu}  ({neu_pct:.1f}%)")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Charts ────────────────────────────────
    c1, c2 = st.columns(2)

    with c1:
        st.subheader("🥧 Distribution")
        fig_pie = go.Figure(go.Pie(
            labels=["Positive", "Negative", "Neutral"],
            values=[pos, neg, neu],
            hole=0.52,
            marker=dict(
                colors=["#3fb950", "#f85149", "#d29922"],
                line=dict(color="#0d1117", width=3),
            ),
            textinfo="label+percent",
            textfont=dict(size=13, color="#e6edf3"),
        ))
        fig_pie.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#e6edf3"),
            showlegend=False,
            margin=dict(t=10, b=10, l=10, r=10),
            annotations=[dict(
                text=f"<b>{total}</b>",
                x=0.5, y=0.5,
                font=dict(size=22, color="#e6edf3"),
                showarrow=False,
            )],
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with c2:
        st.subheader("📈 Count Breakdown")
        fig_bar = go.Figure(go.Bar(
            x=["Positive", "Negative", "Neutral"],
            y=[pos, neg, neu],
            marker_color=["#3fb950", "#f85149", "#d29922"],
            text=[f"{pos_pct:.1f}%", f"{neg_pct:.1f}%", f"{neu_pct:.1f}%"],
            textposition="outside",
            textfont=dict(color="#e6edf3", size=13),
        ))
        fig_bar.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#e6edf3"),
            xaxis=dict(showgrid=False, tickfont=dict(size=13)),
            yaxis=dict(showgrid=True, gridcolor="#21262d"),
            margin=dict(t=30, b=10, l=10, r=10),
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    st.markdown("---")

    # ── Comment Details ───────────────────────
    st.subheader("💬 Comment Details")

    COLOR = {"Positive": "#3fb950", "Negative": "#f85149", "Neutral": "#d29922"}
    EMOJI = {"Positive": "😊", "Negative": "😠", "Neutral": "😐"}

    details = data.get("details", [])
    for item in details:
        comment   = item.get("comment", "")
        sentiment = item.get("sentiment", "Neutral")
        color     = COLOR.get(sentiment, "#d29922")
        emoji     = EMOJI.get(sentiment, "😐")

        st.markdown(
            f"""
            <div style="
                background:#161b22;
                border-left: 4px solid {color};
                border-radius: 8px;
                padding: 12px 16px;
                margin-bottom: 10px;
            ">
                <span style="
                    background:{color}22;
                    color:{color};
                    border:1px solid {color}66;
                    border-radius:20px;
                    padding:2px 12px;
                    font-size:0.78rem;
                    font-weight:700;
                ">{emoji} {sentiment}</span>
                <p style="margin:8px 0 0; color:#c9d1d9; font-size:0.93rem; line-height:1.5;">
                    {comment}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )