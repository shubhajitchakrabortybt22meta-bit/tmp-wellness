import streamlit as st


def inject_global_css() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

        :root {
            --ink: #173b37;
            --ink-soft: #45625e;
            --cream: #fbf8f2;
            --paper: #fffdf9;
            --sand: #f1e9de;
            --sage: #dfe9dd;
            --sage-deep: #5f7d72;
            --clay: #9c5c3b;
            --clay-soft: #efd8c9;
            --gold: #c99a53;
            --line: rgba(23, 59, 55, .12);
            --shadow: 0 22px 60px rgba(43, 54, 45, .10);
        }

        html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
        .stApp { background:
            radial-gradient(circle at 8% 8%, rgba(201,154,83,.10), transparent 26%),
            radial-gradient(circle at 92% 4%, rgba(95,125,114,.10), transparent 24%),
            var(--cream);
            color: var(--ink);
        }
        .block-container { max-width: 1180px; padding-top: 1.55rem; padding-bottom: 2.5rem; }
        h1, h2, h3 { color: var(--ink); letter-spacing: -0.025em; }
        h1, h2 { font-family: 'Playfair Display', serif; }
        p { color: var(--ink-soft); line-height: 1.72; }
        a { text-decoration: none; }

        [data-testid="stHeader"] { background: rgba(251,248,242,.88); backdrop-filter: blur(16px); }
        [data-testid="stDecoration"] { display: none; }
        [data-testid="stToolbar"] { right: 1rem; }
        [data-testid="stNavigation"] { border-bottom: 1px solid var(--line); }

        .tmp-brandbar {
            display:flex; align-items:center; justify-content:space-between; gap:1rem;
            padding:.65rem 0 1rem; border-bottom:1px solid var(--line); margin-bottom:1.25rem;
        }
        .tmp-brand { display:flex; align-items:center; gap:.75rem; }
        .tmp-mark {
            width:42px; height:42px; border-radius:50%; display:grid; place-items:center;
            background:var(--ink); color:#fff; font-family:'Playfair Display',serif;
            font-weight:700; letter-spacing:-.05em; box-shadow:0 8px 22px rgba(23,59,55,.22);
        }
        .tmp-brandname { color:var(--ink); font-size:1.05rem; font-weight:700; }
        .tmp-brandsub { color:var(--ink-soft); font-size:.78rem; margin-top:.05rem; }
        .tmp-trust-chip {
            border:1px solid var(--line); border-radius:999px; padding:.45rem .72rem;
            background:rgba(255,255,255,.58); color:var(--ink-soft); font-size:.78rem;
        }

        .eyebrow {
            display:inline-flex; align-items:center; gap:.45rem; color:var(--clay);
            font-size:.78rem; font-weight:700; letter-spacing:.14em; text-transform:uppercase;
            margin-bottom:.85rem;
        }
        .eyebrow:before { content:""; width:22px; height:1px; background:var(--clay); }
        .display-title {
            font-family:'Playfair Display',serif; font-size:clamp(2.65rem, 6vw, 5.2rem);
            line-height:.98; letter-spacing:-.055em; color:var(--ink); margin:.1rem 0 1.15rem;
        }
        .display-title em { color:var(--clay); font-style:normal; }
        .hero-copy { font-size:1.08rem; max-width:650px; margin-bottom:1.4rem; }
        .microcopy { font-size:.8rem; color:#6e7f7b; margin-top:.55rem; }

        .hero-frame {
            position:relative; padding:14px; background:rgba(255,255,255,.62);
            border:1px solid rgba(23,59,55,.12); border-radius:36px; box-shadow:var(--shadow);
        }
        .hero-frame img { width:100%; display:block; aspect-ratio:1 / 1; object-fit:cover; border-radius:26px; }
        .hero-badge {
            position:absolute; left:-18px; bottom:24px; width:175px; padding:14px 16px;
            border-radius:18px; background:var(--paper); box-shadow:0 14px 38px rgba(23,59,55,.18);
            border:1px solid var(--line);
        }
        .hero-badge strong { display:block; color:var(--ink); font-size:.95rem; }
        .hero-badge span { display:block; color:var(--ink-soft); font-size:.74rem; line-height:1.35; margin-top:.22rem; }

        .pill-row { display:flex; flex-wrap:wrap; gap:.55rem; margin:1rem 0 1.2rem; }
        .pill { padding:.48rem .72rem; border-radius:999px; border:1px solid var(--line); background:rgba(255,255,255,.55); color:var(--ink-soft); font-size:.8rem; }

        div.stButton > button, div.stLinkButton > a {
            border-radius:999px !important; min-height:46px; font-weight:700 !important;
            border:1px solid var(--ink) !important; transition:.2s ease !important;
        }
        div.stButton > button[kind="primary"], div.stLinkButton > a[kind="primary"] {
            background:var(--ink) !important; color:#fff !important;
        }
        div.stButton > button:hover, div.stLinkButton > a:hover { transform:translateY(-1px); box-shadow:0 10px 24px rgba(23,59,55,.15); }

        .section-wrap { padding:4.2rem 0 1.3rem; }
        .section-title { font-family:'Playfair Display',serif; font-size:clamp(2rem,4vw,3.15rem); line-height:1.06; margin:.2rem 0 .7rem; }
        .section-copy { max-width:720px; font-size:1rem; }

        .metric-grid { display:grid; grid-template-columns:repeat(4,1fr); gap:.85rem; margin:1.4rem 0 0; }
        .metric-card { padding:1.15rem; border:1px solid var(--line); background:rgba(255,255,255,.58); border-radius:20px; }
        .metric-number { font-family:'Playfair Display',serif; font-size:1.9rem; color:var(--ink); font-weight:700; }
        .metric-label { font-size:.8rem; color:var(--ink-soft); margin-top:.2rem; line-height:1.4; }

        .workshop-card {
            height:100%; padding:1.45rem; border-radius:26px; border:1px solid var(--line);
            box-shadow:0 18px 45px rgba(47,56,49,.07); overflow:hidden; position:relative;
        }
        .workshop-card.sage { background:linear-gradient(150deg,#f8fbf6 0%,#dfe9dd 100%); }
        .workshop-card.clay { background:linear-gradient(150deg,#fffaf6 0%,#efd8c9 100%); }
        .workshop-card:after { content:""; position:absolute; width:180px; height:180px; border-radius:50%; right:-70px; top:-80px; background:rgba(255,255,255,.38); }
        .card-eyebrow { color:var(--clay); font-size:.72rem; letter-spacing:.12em; font-weight:700; }
        .card-title { font-family:'Playfair Display',serif; color:var(--ink); font-size:1.8rem; line-height:1.08; margin:.7rem 0 .8rem; max-width:88%; }
        .card-copy { font-size:.91rem; min-height:108px; }
        .card-meta { display:flex; flex-wrap:wrap; gap:.5rem; margin:1rem 0; }
        .card-meta span { background:rgba(255,255,255,.62); border:1px solid rgba(23,59,55,.10); border-radius:999px; padding:.4rem .6rem; font-size:.74rem; color:var(--ink-soft); }
        .price-line { display:flex; align-items:flex-end; justify-content:space-between; gap:1rem; border-top:1px solid rgba(23,59,55,.12); padding-top:1rem; margin-top:.5rem; }
        .price { font-family:'Playfair Display',serif; font-size:2rem; color:var(--ink); font-weight:700; }
        .price-note { color:var(--ink-soft); font-size:.72rem; text-align:right; }

        .feature-card { height:100%; padding:1.2rem; border-radius:20px; background:var(--paper); border:1px solid var(--line); }
        .feature-icon { width:36px; height:36px; display:grid; place-items:center; border-radius:12px; background:var(--sage); color:var(--ink); font-weight:700; margin-bottom:.8rem; }
        .feature-title { color:var(--ink); font-weight:700; margin-bottom:.35rem; }
        .feature-copy { color:var(--ink-soft); font-size:.86rem; line-height:1.55; }

        .quote-card { padding:2rem; border-radius:28px; background:var(--ink); color:#fff; box-shadow:var(--shadow); }
        .quote-card p { color:rgba(255,255,255,.84); font-size:1.08rem; }
        .quote-card strong { color:#fff; }

        .profile-card { padding:1.25rem; border-radius:26px; background:var(--paper); border:1px solid var(--line); box-shadow:var(--shadow); }
        .profile-card img { width:100%; border-radius:18px; display:block; }
        .credential-list { display:grid; gap:.75rem; }
        .credential { display:flex; gap:.7rem; align-items:flex-start; padding:.9rem 0; border-bottom:1px solid var(--line); }
        .credential:last-child { border-bottom:none; }
        .credential-dot { width:26px; height:26px; flex:0 0 26px; display:grid; place-items:center; border-radius:50%; background:var(--sage); color:var(--ink); font-size:.75rem; font-weight:700; }
        .credential b { display:block; color:var(--ink); font-size:.93rem; }
        .credential span { color:var(--ink-soft); font-size:.82rem; }

        .article-card { height:100%; padding:1.25rem; border:1px solid var(--line); border-radius:20px; background:rgba(255,255,255,.65); }
        .article-cat { color:var(--clay); font-size:.72rem; font-weight:700; letter-spacing:.1em; text-transform:uppercase; }
        .article-title { font-family:'Playfair Display',serif; color:var(--ink); font-size:1.35rem; line-height:1.18; margin:.6rem 0; }
        .article-meta { color:#70817d; font-size:.75rem; margin-top:.85rem; }

        .legal-box { max-width:900px; padding:1.6rem; border:1px solid var(--line); border-radius:22px; background:rgba(255,255,255,.68); }
        .legal-box h3 { font-family:'DM Sans',sans-serif; font-size:1rem; margin-top:1.55rem; }
        .legal-box li { color:var(--ink-soft); margin:.35rem 0; line-height:1.6; }

        .cta-band { margin-top:4rem; padding:2rem; border-radius:28px; background:linear-gradient(130deg,var(--ink),#2f5d56); color:#fff; }
        .cta-band h2 { color:#fff; margin:.15rem 0 .55rem; }
        .cta-band p { color:rgba(255,255,255,.78); max-width:680px; }

        .footer { margin-top:3.5rem; padding:1.35rem 0 .5rem; border-top:1px solid var(--line); color:#6d7e7a; font-size:.76rem; display:flex; justify-content:space-between; gap:1rem; flex-wrap:wrap; }

        [data-testid="stExpander"] { border:1px solid var(--line) !important; border-radius:16px !important; background:rgba(255,255,255,.55); }
        [data-testid="stForm"] { border:1px solid var(--line); border-radius:24px; padding:1.2rem; background:rgba(255,255,255,.6); }
        [data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea, [data-testid="stSelectbox"] > div > div { border-radius:12px !important; }

        @media (max-width: 820px) {
            .block-container { padding-left:1rem; padding-right:1rem; }
            .display-title { font-size:3rem; }
            .metric-grid { grid-template-columns:repeat(2,1fr); }
            .tmp-trust-chip { display:none; }
            .hero-badge { left:8px; bottom:10px; }
            .card-copy { min-height:auto; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
