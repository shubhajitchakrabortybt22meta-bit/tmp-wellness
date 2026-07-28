import streamlit as st

from components.ui import render_legal_intro

render_legal_intro(
    "Medical and Wellness Disclaimer",
    "29 July 2026",
    "Please read this page before registering for or participating in any TMP Wellness workshop.",
)

st.markdown(
    """
    <div class="legal-box">
      <h3>Educational information only</h3>
      <p>All website content, workshops, discussions, yoga, breathwork, spiritual reflections and Indic wellness material are provided for general education and wellbeing. They are not personalised medical, psychiatric, psychological, sexological, legal or other professional advice.</p>
      <h3>No diagnosis or treatment relationship</h3>
      <p>Purchasing or attending a workshop does not create a therapist–client, doctor–patient or other clinical treatment relationship. No condition is diagnosed or treated through the website.</p>
      <h3>Mental-health concerns</h3>
      <p>People experiencing severe distress, trauma symptoms, suicidal thoughts, psychosis, substance withdrawal or significant impairment should seek timely support from an appropriately qualified professional or emergency service.</p>
      <h3>Physical practices</h3>
      <p>Yoga and breathwork may not be suitable for everyone. Participants with an injury, pregnancy, cardiovascular or respiratory condition, dizziness, recent surgery or other health concern should consult an appropriate clinician and modify or avoid practices as needed.</p>
      <h3>Sexual wellness</h3>
      <p>The sexual wellness workshop is for adults aged 18 or above and is educational and non-explicit. It does not diagnose or treat sexual dysfunction, infertility, infections, hormonal conditions or relationship abuse. Seek qualified medical or therapeutic care where relevant.</p>
      <h3>Indic and spiritual perspectives</h3>
      <p>Traditional or spiritual ideas are presented as reflective educational perspectives, not as scientifically proven cures. Participants may engage selectively according to their beliefs, comfort and health needs.</p>
      <h3>No guaranteed outcome</h3>
      <p>Experiences differ. TMP Wellness does not guarantee symptom relief, relationship outcomes, performance improvement, healing, spiritual transformation or any financial or professional benefit.</p>
      <h3>Emergency situations</h3>
      <p>This website, its forms, email and WhatsApp channels are not continuously monitored emergency services. In immediate danger, contact local emergency services without delay.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.error("Do not use marketing phrases such as ‘cure anxiety’, ‘treat depression’, ‘fix erectile dysfunction’ or ‘guaranteed healing’ unless a legally authorised clinical service and evidence support the exact claim.")
