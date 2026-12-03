from textwrap import dedent

import streamlit as st


def inject_global_css() -> None:
    css = dedent(
        """
        <style>
        @import url(
            'https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap'
        );

        :root {
            --ink: #173b37;
            --ink-soft: #45625e;
            --cream: #fbf8f2;
            --paper: #fffdf9;
            --sage: #dfe9dd;
            --clay: #9c5c3b;
            --clay-soft: #efd8c9;
            --line: rgba(23, 59, 55, 0.12);
            --shadow: 0 22px 60px rgba(43, 54, 45, 0.10);
        }

        html,
        body,
        [class*="css"] {
            font-family: 'DM Sans', sans-serif;
        }

        .stApp {
            background:
                radial-gradient(
                    circle at 8% 8%,
                    rgba(201, 154, 83, 0.10),
                    transparent 26%
                ),
                radial-gradient(
                    circle at 92% 4%,
                    rgba(95, 125, 114, 0.10),
                    transparent 24%
                ),
                var(--cream);

            color: var(--ink);
        }

        .block-container {
            max-width: 1180px;
            padding-top: 1.35rem;
            padding-bottom: 2.5rem;
        }

        h1,
        h2,
        h3 {
            color: var(--ink);
            letter-spacing: -0.025em;
        }

        /* !important: Streamlit's own heading font rule is more specific. */
        h1,
        h2 {
            font-family: 'Playfair Display', serif !important;
        }

        p {
            color: var(--ink-soft);
            line-height: 1.72;
        }

        a {
            text-decoration: none;
        }

        [data-testid="stHeader"] {
            background: rgba(251, 248, 242, 0.88);
            backdrop-filter: blur(16px);
        }

        [data-testid="stDecoration"] {
            display: none;
        }

        [data-testid="stToolbar"] {
            right: 1rem;
        }

        [data-testid="stNavigation"] {
            border-bottom: 1px solid var(--line);
        }

        /* Header brand */

        .tmp-brandbar {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1.25rem;
        
            margin-top: 2.5rem;
            margin-bottom: 1.25rem;
            padding-bottom: 1rem;
        
            border-bottom: 1px solid var(--line);
        }
        
        .tmp-brand {
            display: grid;
        
            grid-template-columns: 46px auto;
            grid-template-rows: 23px 23px;
        
            column-gap: 14px;
            row-gap: 0;
        
            align-items: center;
        }
        
        .tmp-mark {
            grid-column: 1;
            grid-row: 1 / 3;
        
            width: 46px;
            height: 46px;
        
            display: flex;
            align-items: center;
            justify-content: center;
        
            border-radius: 50%;
        
            background: var(--ink);
            color: white;
        
            font-family: 'Playfair Display', serif;
            font-size: 1rem;
            font-weight: 700;
            line-height: 1;
        }
        
        .tmp-brandname {
            grid-column: 2;
            grid-row: 1;
        
            align-self: end;
        
            color: var(--ink);
        
            font-size: 1.05rem;
            font-weight: 700;
            line-height: 1;
            white-space: nowrap;
        }
        
        .tmp-brandsub {
            grid-column: 2;
            grid-row: 2;
        
            align-self: start;
        
            margin-top: 5px;
        
            color: var(--ink-soft);
        
            font-size: 0.78rem;
            line-height: 1;
            white-space: nowrap;
        }
        
        .tmp-trust-chip {
            padding: 0.48rem 0.78rem;
        
            border: 1px solid var(--line);
            border-radius: 999px;
        
            background: rgba(255, 255, 255, 0.62);
            color: var(--ink-soft);
        
            font-size: 0.78rem;
            white-space: nowrap;
        }

        /* Headings */

        .eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;

            color: var(--clay);

            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            text-transform: uppercase;

            margin-bottom: 0.85rem;
        }

        .eyebrow::before {
            content: "";

            width: 22px;
            height: 1px;

            background: var(--clay);
        }

        .display-title {
            font-family: 'Playfair Display', serif;

            font-size: clamp(
                2.65rem,
                6vw,
                5.2rem
            );

            line-height: 0.98;
            letter-spacing: -0.055em;

            color: var(--ink);

            margin: 0.1rem 0 1.15rem;
        }

        .display-title em {
            color: var(--clay);
            font-style: normal;
        }

        .hero-copy {
            max-width: 650px;

            font-size: 1.08rem;

            margin-bottom: 1.4rem;
        }

        .microcopy {
            color: #6e7f7b;

            font-size: 0.8rem;

            margin-top: 0.55rem;
        }

        /* Hero photograph */

        .hero-frame {
            position: relative;

            padding: 14px;

            background: rgba(255, 255, 255, 0.62);

            border:
                1px solid rgba(23, 59, 55, 0.12);

            border-radius: 36px;

            box-shadow: var(--shadow);
        }

        .hero-frame img {
            width: 100%;
            display: block;

            aspect-ratio: 1 / 1;
            object-fit: cover;

            border-radius: 26px;
        }

        .hero-badge {
            position: absolute;

            left: -18px;
            bottom: 24px;

            width: 190px;

            padding: 14px 16px;

            border-radius: 18px;
            border: 1px solid var(--line);

            background: var(--paper);

            box-shadow:
                0 14px 38px rgba(23, 59, 55, 0.18);
        }

        .hero-badge strong {
            display: block;

            color: var(--ink);

            font-size: 0.95rem;
        }

        .hero-badge span {
            display: block;

            color: var(--ink-soft);

            font-size: 0.74rem;
            line-height: 1.35;

            margin-top: 0.22rem;
        }

        /* Hero pills */

        .pill-row {
            display: flex;
            flex-wrap: wrap;

            gap: 0.55rem;

            margin: 1rem 0 1.2rem;
        }

        .pill {
            padding: 0.48rem 0.72rem;

            border-radius: 999px;
            border: 1px solid var(--line);

            background: rgba(255, 255, 255, 0.55);
            color: var(--ink-soft);

            font-size: 0.8rem;
        }

        /* Buttons */

        div.stButton > button,
        div.stFormSubmitButton > button,
        div.stLinkButton > a {
            min-height: 46px;

            border-radius: 999px !important;
            border: 1px solid var(--ink) !important;

            font-weight: 700 !important;

            transition: 0.2s ease !important;
        }

        div.stButton > button[kind="primary"],
        div.stFormSubmitButton > button[kind="primaryFormSubmit"],
        div.stLinkButton > a[kind="primary"] {
            background: var(--ink) !important;
            color: #ffffff !important;
        }

        /* Button labels render as <p>; without this the global p colour
           turns them dark-on-dark. */
        div.stButton > button p,
        div.stFormSubmitButton > button p,
        div.stLinkButton > a p {
            color: inherit !important;
        }

        div.stButton > button:hover,
        div.stFormSubmitButton > button:hover,
        div.stLinkButton > a:hover {
            transform: translateY(-1px);

            box-shadow:
                0 10px 24px rgba(23, 59, 55, 0.15);
        }

        div.stButton > button:disabled,
        div.stButton > button:disabled:hover {
            opacity: 0.55;
            cursor: not-allowed;

            transform: none;
            box-shadow: none;
        }

        /* Sections */

        .section-wrap {
            padding: 4.2rem 0 1.3rem;
        }

        .section-title {
            font-family: 'Playfair Display', serif;

            font-size: clamp(
                2rem,
                4vw,
                3.15rem
            );

            line-height: 1.06;

            margin: 0.2rem 0 0.7rem;
        }

        .section-copy {
            max-width: 720px;
            font-size: 1rem;
        }

        /* Statistics */

        .metric-grid {
            display: grid;

            grid-template-columns:
                repeat(4, 1fr);

            gap: 0.85rem;

            margin: 1.4rem 0 0;
        }

        .metric-card {
            padding: 1.15rem;

            border: 1px solid var(--line);
            border-radius: 20px;

            background: rgba(255, 255, 255, 0.58);
        }

        .metric-number {
            font-family: 'Playfair Display', serif;

            font-size: 1.9rem;
            font-weight: 700;

            color: var(--ink);
        }

        .metric-label {
            color: var(--ink-soft);

            font-size: 0.8rem;
            line-height: 1.4;

            margin-top: 0.2rem;
        }

        /* Workshop cards */

        .workshop-card {
            position: relative;
            overflow: hidden;

            height: 100%;

            padding: 1.45rem;

            border-radius: 26px;
            border: 1px solid var(--line);

            box-shadow:
                0 18px 45px rgba(47, 56, 49, 0.07);
        }

        .workshop-card.sage {
            background:
                linear-gradient(
                    150deg,
                    #f8fbf6 0%,
                    #dfe9dd 100%
                );
        }

        .workshop-card.clay {
            background:
                linear-gradient(
                    150deg,
                    #fffaf6 0%,
                    #efd8c9 100%
                );
        }

        .workshop-card::after {
            content: "";

            position: absolute;

            width: 180px;
            height: 180px;

            right: -70px;
            top: -80px;

            border-radius: 50%;

            background: rgba(255, 255, 255, 0.38);
        }

        .card-eyebrow {
            color: var(--clay);

            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.12em;
        }

        .card-title {
            max-width: 88%;

            font-family: 'Playfair Display', serif;

            color: var(--ink);

            font-size: 1.8rem;
            line-height: 1.08;

            margin: 0.7rem 0 0.8rem;
        }

        .card-copy {
            min-height: 108px;

            font-size: 0.91rem;
        }

        .card-meta {
            display: flex;
            flex-wrap: wrap;

            gap: 0.5rem;

            margin: 1rem 0;
        }

        .card-meta span {
            padding: 0.4rem 0.6rem;

            border-radius: 999px;
            border:
                1px solid rgba(23, 59, 55, 0.10);

            background: rgba(255, 255, 255, 0.62);
            color: var(--ink-soft);

            font-size: 0.74rem;
        }

        .price-line {
            display: flex;
            align-items: flex-end;
            justify-content: space-between;

            gap: 1rem;

            padding-top: 1rem;
            margin-top: 0.5rem;

            border-top:
                1px solid rgba(23, 59, 55, 0.12);
        }

        .price {
            font-family: 'Playfair Display', serif;

            color: var(--ink);

            font-size: 2rem;
            font-weight: 700;
        }

        .price-note {
            color: var(--ink-soft);

            font-size: 0.72rem;
            text-align: right;
        }

        /* Feature cards */

        .feature-card {
            height: 100%;

            padding: 1.2rem;

            border-radius: 20px;
            border: 1px solid var(--line);

            background: var(--paper);
        }

        .feature-icon {
            width: 36px;
            height: 36px;

            display: grid;
            place-items: center;

            margin-bottom: 0.8rem;

            border-radius: 12px;

            background: var(--sage);
            color: var(--ink);

            font-weight: 700;
        }

        .feature-title {
            color: var(--ink);

            font-weight: 700;

            margin-bottom: 0.35rem;
        }

        .feature-copy {
            color: var(--ink-soft);

            font-size: 0.86rem;
            line-height: 1.55;
        }

        /* Other cards */

        .quote-card {
            padding: 2rem;

            border-radius: 28px;

            background: var(--ink);
            color: #ffffff;

            box-shadow: var(--shadow);
        }

        .quote-card p {
            color: rgba(255, 255, 255, 0.84);
            font-size: 1.08rem;
        }

        .quote-card strong {
            color: #ffffff;
        }

        .profile-card {
            padding: 1.25rem;

            border-radius: 26px;
            border: 1px solid var(--line);

            background: var(--paper);

            box-shadow: var(--shadow);
        }

        .profile-card img {
            width: 100%;
            display: block;

            border-radius: 18px;
        }

        .credential-list {
            display: grid;
            gap: 0.75rem;
        }

        .credential {
            display: flex;
            align-items: flex-start;

            gap: 0.7rem;

            padding: 0.9rem 0;

            border-bottom: 1px solid var(--line);
        }

        .credential:last-child {
            border-bottom: none;
        }

        .credential-dot {
            width: 26px;
            height: 26px;
            flex: 0 0 26px;

            display: grid;
            place-items: center;

            border-radius: 50%;

            background: var(--sage);
            color: var(--ink);

            font-size: 0.75rem;
            font-weight: 700;
        }

        .credential b {
            display: block;

            color: var(--ink);

            font-size: 0.93rem;
        }

        .credential span {
            color: var(--ink-soft);

            font-size: 0.82rem;
        }

        .article-card {
            height: 100%;

            padding: 1.25rem;

            border-radius: 20px;
            border: 1px solid var(--line);

            background: rgba(255, 255, 255, 0.65);
        }

        .article-cat {
            color: var(--clay);

            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.1em;
            text-transform: uppercase;
        }

        .article-title {
            font-family: 'Playfair Display', serif;

            color: var(--ink);

            font-size: 1.35rem;
            line-height: 1.18;

            margin: 0.6rem 0;
        }

        .article-meta {
            color: #70817d;

            font-size: 0.75rem;

            margin-top: 0.85rem;
        }

        /* Legal pages */

        .legal-box {
            max-width: 900px;

            padding: 1.6rem;

            border-radius: 22px;
            border: 1px solid var(--line);

            background: rgba(255, 255, 255, 0.68);
        }

        .legal-box h3 {
            font-family: 'DM Sans', sans-serif;

            font-size: 1rem;

            margin-top: 1.55rem;
        }

        .legal-box li {
            color: var(--ink-soft);

            line-height: 1.6;

            margin: 0.35rem 0;
        }

        /* CTA */

        .cta-band {
            margin-top: 4rem;
            padding: 2rem;

            border-radius: 28px;

            background:
                linear-gradient(
                    130deg,
                    var(--ink),
                    #2f5d56
                );

            color: #ffffff;
        }

        .cta-band h2 {
            color: #ffffff;

            margin: 0.15rem 0 0.55rem;
        }

        .cta-band p {
            max-width: 680px;

            color: rgba(255, 255, 255, 0.78);
        }

        /* Footer */

        .footer {
            display: flex;
            justify-content: space-between;
            flex-wrap: wrap;

            gap: 1rem;

            margin-top: 3.5rem;
            padding: 1.35rem 0 0.5rem;

            border-top: 1px solid var(--line);

            color: #6d7e7a;

            font-size: 0.76rem;
        }

        /* Streamlit components */

        [data-testid="stExpander"] {
            border: 1px solid var(--line) !important;
            border-radius: 16px !important;

            background: rgba(255, 255, 255, 0.55);
        }

        [data-testid="stForm"] {
            padding: 1.2rem;

            border: 1px solid var(--line);
            border-radius: 24px;

            background: rgba(255, 255, 255, 0.60);
        }

        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea,
        [data-testid="stSelectbox"] > div > div {
            border-radius: 12px !important;
        }

        /* Tablet */

        @media (max-width: 820px) {
            .block-container {
                padding-left: 1rem;
                padding-right: 1rem;
            }

            .display-title {
                font-size: 3rem;
            }

            .metric-grid {
                grid-template-columns:
                    repeat(2, 1fr);
            }

            .tmp-trust-chip {
                display: none;
            }

            .tmp-brandsub {
                white-space: normal;
            }

            .hero-badge {
                left: 8px;
                bottom: 10px;
            }

            .card-copy {
                min-height: auto;
            }
        }

        /* Mobile */

        @media (max-width: 480px) {
            .tmp-brandbar {
                padding-top: 0.25rem;
            }

            .tmp-brand {
                grid-template-columns:
                    42px auto;

                column-gap: 10px;
            }

            .tmp-mark {
                width: 42px;
                height: 42px;
            }

            .tmp-brandname {
                font-size: 0.98rem;
            }

            .tmp-brandsub {
                font-size: 0.70rem;
            }
        }
        </style>
        """
    ).strip()

    st.markdown(
        css,
        unsafe_allow_html=True,
    )