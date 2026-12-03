import streamlit as st

from components.ui import mailto_url, render_article_card, safe_whatsapp_button, section_heading
from content import BLOG_POSTS

st.markdown('<div class="eyebrow">FREE LEARNING</div>', unsafe_allow_html=True)
st.markdown('<h1 class="display-title" style="font-size:clamp(2.7rem,5vw,4.5rem)">Small practices for<br><em>everyday wellbeing.</em></h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-copy">A growing library of responsible, easy-to-read resources on mental clarity, emotional balance and intimate wellbeing.</p>', unsafe_allow_html=True)

columns = st.columns(3, gap="medium")
for column, post in zip(columns, BLOG_POSTS):
    with column:
        render_article_card(post)

section_heading("FREE DOWNLOAD", "The 7-Day Mental Reset Checklist")
left, right = st.columns([1.2, 0.8], gap="large")
with left:
    st.write("A simple one-page daily guide with breath pauses, screen boundaries, reflective questions and a realistic evening reset.")
    st.markdown("**Use it to:**")
    st.markdown("✓ Notice mental overload earlier")
    st.markdown("✓ Create a five-minute pause during busy days")
    st.markdown("✓ Build a gentle routine without perfectionism")
with right:
    st.markdown('<div class="quote-card"><p>“Wellness becomes sustainable when the practice is small enough to repeat and meaningful enough to remember.”</p><strong>TMP Wellness</strong></div>', unsafe_allow_html=True)

with st.form("resource_signup"):
    st.markdown("### Get the checklist when it launches")
    name = st.text_input("Name")
    email = st.text_input("Email")
    consent = st.checkbox("I agree to receive this resource and occasional workshop updates.")
    submitted = st.form_submit_button("Join the resource list", type="primary", width="stretch")
if submitted:
    if not name.strip() or "@" not in email or not consent:
        st.error("Please enter your name, a valid email and confirm consent.")
    else:
        # The site has no backend, so the visitor sends the request
        # themselves through WhatsApp or their email app.
        request = (
            "Hello TMP Wellness, please send me the 7-Day Mental Reset Checklist when it launches.\n\n"
            f"Name: {name.strip()}\n"
            f"Email: {email.strip()}"
        )
        st.success("Almost done: send your request on WhatsApp or by email. Your details are already filled in.")
        wa_col, mail_col = st.columns(2)
        with wa_col:
            safe_whatsapp_button("Send on WhatsApp", request, primary=True, key="resource-send-wa")
        with mail_col:
            st.link_button("Send by email", mailto_url("Checklist request", request), width="stretch", key="resource-send-mail")
