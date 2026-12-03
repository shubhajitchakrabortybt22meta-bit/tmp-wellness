import streamlit as st

from components.styles import inject_global_css
from components.ui import render_brand_bar, render_footer
from config import CONTACT_EMAIL

st.set_page_config(
    page_title="TMP Wellness",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items={
        "Get help": f"mailto:{CONTACT_EMAIL}",
        "About": "TMP Wellness offers educational live workshops in psychology-informed and holistic wellbeing.",
    },
)

inject_global_css()
render_brand_bar()

pages = {
    "": [
        st.Page("views/home.py", title="Home", icon=":material/home:", default=True),
        st.Page("views/workshops.py", title="Workshops", icon=":material/event:", url_path="workshops"),
        st.Page("views/about.py", title="About Mr. Naveen", icon=":material/person:", url_path="about"),
    ],
    "Explore": [
        st.Page("views/resources.py", title="Resources & Blog", icon=":material/menu_book:", url_path="resources"),
        st.Page("views/contact.py", title="Contact", icon=":material/mail:", url_path="contact"),
    ],
    "Policies": [
        st.Page("views/privacy.py", title="Privacy Policy", icon=":material/shield:", url_path="privacy"),
        st.Page("views/terms.py", title="Terms & Refunds", icon=":material/receipt_long:", url_path="terms"),
        st.Page("views/disclaimer.py", title="Wellness Disclaimer", icon=":material/health_and_safety:", url_path="disclaimer"),
    ],
}

navigation = st.navigation(pages, position="top")
navigation.run()
render_footer()
