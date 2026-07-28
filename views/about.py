import streamlit as st

from components.ui import render_metric_grid, render_profile_card_image, section_heading
from content import EXPERT_FACTS

st.markdown('<div class="eyebrow">ABOUT YOUR FACILITATOR</div>', unsafe_allow_html=True)
st.markdown('<h1 class="display-title" style="font-size:clamp(2.7rem,5vw,4.5rem)">Professional guidance.<br><em>Human conversation.</em></h1>', unsafe_allow_html=True)

left, right = st.columns([0.78, 1.22], gap="large", vertical_alignment="top")
with left:
    render_profile_card_image()
with right:
    st.markdown(
        """
        <h2 class="section-title">Naveen Kumar Mandhotra</h2>
        <p><strong>Consultant Psychologist · CBT Practitioner · Workshop Expert</strong></p>
        <p>Naveen Kumar Mandhotra has more than 12 years of professional experience in psychological wellbeing, student support and capacity-building programmes.</p>
        <p>He has conducted 250+ workshops on mental health, student wellbeing and psychological skills, and has worked with educational institutions and corporate mental-health programmes.</p>
        <p>His work combines structured psychological understanding with practical reflection and culturally familiar wellbeing practices. TMP Wellness is designed to make that learning accessible through focused live workshops.</p>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="credential-list">
          <div class="credential"><div class="credential-dot">✓</div><div><b>Member — American Psychological Association (APA)</b><span>Professional membership stated in the supplied profile.</span></div></div>
          <div class="credential"><div class="credential-dot">✓</div><div><b>CBT Expert and Practitioner</b><span>Uses structured, skills-oriented psychological perspectives.</span></div></div>
          <div class="credential"><div class="credential-dot">✓</div><div><b>Psychologist at Punjab Engineering College</b><span>Experienced in student wellbeing and institutional support.</span></div></div>
          <div class="credential"><div class="credential-dot">✓</div><div><b>Capacity-Building Workshop Facilitator</b><span>Programmes for educational institutions and organisations.</span></div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )

render_metric_grid(EXPERT_FACTS)

section_heading("FACILITATION STYLE", "Clear, grounded and non-judgmental.")
cols = st.columns(3)
items = [
    ("01", "Explain simply", "Complex ideas are translated into language that participants can use in daily life."),
    ("02", "Practise together", "Sessions include guided exercises, reflection prompts and opportunities to ask questions."),
    ("03", "Respect boundaries", "Personal disclosures are never forced, and sensitive topics are handled with dignity."),
]
for col, (num, title, copy) in zip(cols, items):
    with col:
        st.markdown(f'<div class="feature-card"><div class="feature-icon">{num}</div><div class="feature-title">{title}</div><div class="feature-copy">{copy}</div></div>', unsafe_allow_html=True)

st.warning("Publishing note: verify the exact professional designation, institutional role, memberships and permission to display the supplied profile image before the website goes live.")
