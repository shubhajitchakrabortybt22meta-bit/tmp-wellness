import streamlit as st

from components.ui import safe_link_button, safe_whatsapp_button, section_heading
from config import PRIVATE_QUESTION_FORM_URL
from content import WORKSHOPS

st.markdown('<div class="eyebrow">LIVE PROGRAMMES</div>', unsafe_allow_html=True)
st.markdown('<h1 class="display-title" style="font-size:clamp(2.7rem,5vw,4.5rem)">Workshops for the mind,<br><em>body and inner life.</em></h1>', unsafe_allow_html=True)
st.markdown('<p class="hero-copy">Every programme is structured as a two-day live experience with guided learning, practical exercises and time for questions.</p>', unsafe_allow_html=True)

selected = st.session_state.pop("selected_workshop", None)
labels = [w["short_title"] for w in WORKSHOPS]
default_index = next((i for i, w in enumerate(WORKSHOPS) if w["slug"] == selected), 0)
tabs = st.tabs(labels)

for tab, workshop in zip(tabs, WORKSHOPS):
    with tab:
        st.write("")
        left, right = st.columns([1.25, 0.75], gap="large")
        with left:
            st.markdown(f'<div class="eyebrow">{workshop["eyebrow"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<h2 class="section-title">{workshop["title"]}</h2>', unsafe_allow_html=True)
            st.write(workshop["description"])
            st.markdown(f"**Schedule:** {workshop['schedule']}")
            st.markdown(f"**Who it is for:** {workshop['audience']}")
            st.markdown("### What you will take away")
            for outcome in workshop["outcomes"]:
                st.markdown(f"✓ {outcome}")
        with right:
            st.markdown(
                f"""
                <div class="workshop-card {workshop['tone']}">
                  <div class="card-eyebrow">REGISTRATION</div>
                  <div class="card-title">Two live days</div>
                  <p>Guided session · Practical exercises · Participant Q&A · Joining instructions after confirmation</p>
                  <div class="price-line"><div class="price">{workshop['price']}</div><div class="price-note">one-time fee<br>per participant</div></div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.write("")
            safe_link_button(f"Reserve seat · {workshop['price']}", workshop["payment_url"], key=f"pay-{workshop['slug']}")
            safe_whatsapp_button(
                "Ask a question on WhatsApp",
                f"Hello TMP Wellness, I have a question about the {workshop['title']} workshop.",
                key=f"wa-{workshop['slug']}",
            )
            st.caption(workshop["age_note"])

section_heading("HOW IT WORKS", "A simple registration journey.")
steps = [
    ("1", "Choose a workshop", "Review the objectives, audience and safety notes."),
    ("2", "Complete registration", "Pay through the verified Razorpay payment page."),
    ("3", "Receive access", "Get confirmation, preparation notes and the live session link."),
    ("4", "Join both days", "Attend, practise and ask questions in a respectful environment."),
]
columns = st.columns(4)
for column, (num, title, copy) in zip(columns, steps):
    with column:
        st.markdown(f'<div class="feature-card"><div class="feature-icon">{num}</div><div class="feature-title">{title}</div><div class="feature-copy">{copy}</div></div>', unsafe_allow_html=True)

section_heading("PRIVACY OPTION", "Sensitive question? Submit it before the workshop.")
st.write("Use a private form and avoid unnecessary identifying information. The facilitator may group similar questions while answering.")
st.link_button("Open private question form", PRIVATE_QUESTION_FORM_URL, use_container_width=False)
st.info("Before launch, replace the placeholder form with a controlled Tally or Google Form and clearly state how responses will be stored and deleted.")
