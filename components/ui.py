from __future__ import annotations

import base64
from html import escape
from pathlib import Path
from urllib.parse import quote

import streamlit as st

from config import CONTACT_EMAIL, SITE_NAME, TAGLINE, WHATSAPP_NUMBER

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"


def _image_data_uri(filename: str) -> str:
    path = ASSETS / filename
    suffix = path.suffix.lower().lstrip(".")
    mime = "jpeg" if suffix in {"jpg", "jpeg"} else suffix
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:image/{mime};base64,{encoded}"


def render_brand_bar() -> None:
    st.markdown(
        f"""
        <div class="tmp-brandbar">
          <div class="tmp-brand">
            <div class="tmp-mark">TMP</div>
            <div>
              <div class="tmp-brandname">{escape(SITE_NAME)}</div>
              <div class="tmp-brandsub">Psychology · Yoga · Conscious wellbeing</div>
            </div>
          </div>
          <div class="tmp-trust-chip">Live workshops · Confidential learning · Adults 18+</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_footer() -> None:
    st.markdown(
        f"""
        <div class="footer">
          <span>© 2026 {escape(SITE_NAME)}. Educational wellness programmes.</span>
          <span>{escape(CONTACT_EMAIL)} · Not a substitute for medical or emergency care.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def section_heading(eyebrow: str, title: str, copy: str = "") -> None:
    copy_html = f'<p class="section-copy">{escape(copy)}</p>' if copy else ""
    st.markdown(
        f"""
        <div class="section-wrap">
          <div class="eyebrow">{escape(eyebrow)}</div>
          <h2 class="section-title">{title}</h2>
          {copy_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_portrait() -> None:
    uri = _image_data_uri("naveen_portrait.jpg")
    st.markdown(
        f"""
        <div class="hero-frame">
          <img src="{uri}" alt="Naveen Kumar Mandhotra">
          <div class="hero-badge">
            <strong>Naveen Kumar Mandhotra</strong>
            <span>Consultant Psychologist · CBT Practitioner · Workshop Facilitator</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_profile_card_image() -> None:
    uri = _image_data_uri("naveen_profile_card.jpeg")
    st.markdown(
        f'<div class="profile-card"><img src="{uri}" alt="Naveen Kumar Mandhotra professional profile"></div>',
        unsafe_allow_html=True,
    )


def render_metric_grid(metrics: list[tuple[str, str]]) -> None:
    cards = "".join(
        f'<div class="metric-card"><div class="metric-number">{escape(value)}</div><div class="metric-label">{escape(label)}</div></div>'
        for value, label in metrics
    )
    st.markdown(f'<div class="metric-grid">{cards}</div>', unsafe_allow_html=True)


def render_workshop_card(workshop: dict) -> None:
    st.markdown(
        f"""
        <div class="workshop-card {escape(workshop['tone'])}">
          <div class="card-eyebrow">{escape(workshop['eyebrow'])}</div>
          <div class="card-title">{escape(workshop['title'])}</div>
          <p class="card-copy">{escape(workshop['description'])}</p>
          <div class="card-meta">
            <span>{escape(workshop['duration'])}</span>
            <span>Live online</span>
            <span>18+ only</span>
          </div>
          <div class="price-line">
            <div class="price">{escape(workshop['price'])}</div>
            <div class="price-note">per participant<br>for both days</div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_feature(icon: str, title: str, copy: str) -> None:
    st.markdown(
        f"""
        <div class="feature-card">
          <div class="feature-icon">{escape(icon)}</div>
          <div class="feature-title">{escape(title)}</div>
          <div class="feature-copy">{escape(copy)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_article_card(post: dict) -> None:
    st.markdown(
        f"""
        <div class="article-card">
          <div class="article-cat">{escape(post['category'])}</div>
          <div class="article-title">{escape(post['title'])}</div>
          <p>{escape(post['excerpt'])}</p>
          <div class="article-meta">{escape(post['read_time'])} · Coming soon</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def whatsapp_url(message: str) -> str:
    return f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(message)}"


def safe_link_button(label: str, url: str, *, primary: bool = True, key: str | None = None) -> None:
    # A visible warning is more useful than silently opening placeholder links.
    if "replace-" in url:
        st.button(f"{label} · configure link", type="primary" if primary else "secondary", use_container_width=True, key=key, disabled=True)
    else:
        st.link_button(label, url, type="primary" if primary else "secondary", use_container_width=True)


def safe_whatsapp_button(label: str, message: str, *, key: str | None = None) -> None:
    if WHATSAPP_NUMBER == "910000000000":
        st.button(f"{label} · configure number", use_container_width=True, key=key, disabled=True)
    else:
        st.link_button(label, whatsapp_url(message), use_container_width=True)


def render_legal_intro(title: str, updated: str, intro: str) -> None:
    st.markdown(
        f"""
        <div class="eyebrow">LEGAL & SAFETY</div>
        <h1 class="section-title">{escape(title)}</h1>
        <p class="section-copy">{escape(intro)}</p>
        <p class="microcopy">Last updated: {escape(updated)}</p>
        """,
        unsafe_allow_html=True,
    )
