import streamlit as st

from components.ui import render_legal_intro
from config import CONTACT_EMAIL

render_legal_intro(
    "Terms and Refund Policy",
    "29 July 2026",
    "These starter terms describe workshop access, participant conduct, rescheduling and refunds. Confirm the final commercial policy before accepting payments.",
)

st.markdown(
    f"""
    <div class="legal-box">
      <h3>1. Educational service</h3>
      <p>TMP Wellness workshops provide general education and guided wellbeing practices. They are not individual therapy, diagnosis, medical treatment or guaranteed solutions.</p>
      <h3>2. Eligibility</h3>
      <p>Participants must be 18 or older for the currently listed workshops, especially the sexual wellness programme.</p>
      <h3>3. Registration and access</h3>
      <p>A seat is confirmed only after successful payment and confirmation. Joining links are personal and must not be shared, resold or published.</p>
      <h3>4. Participant conduct</h3>
      <ul><li>Respect privacy, consent and different viewpoints.</li><li>Do not record, screenshot or distribute participant discussions without explicit permission.</li><li>Do not use abusive, discriminatory, sexually explicit or harassing language.</li><li>The facilitator may remove a participant who breaches safety or conduct rules.</li></ul>
      <h3>5. Refund proposal</h3>
      <ul><li>Cancellation at least 48 hours before Day 1: refund after payment-gateway charges, or one free cohort transfer.</li><li>Cancellation within 48 hours of Day 1: no cash refund; one cohort transfer may be offered at TMP Wellness's discretion.</li><li>No-show or partial attendance: no refund.</li><li>If TMP Wellness cancels the cohort: full refund or free transfer, chosen by the participant.</li></ul>
      <h3>6. Rescheduling</h3>
      <p>Session dates may be changed because of facilitator illness, technology failure, insufficient cohort size or circumstances beyond reasonable control. Participants will be informed through the registered contact details.</p>
      <h3>7. Recordings and materials</h3>
      <p>Any worksheets, slides or recordings are for personal use only unless written permission states otherwise. Participant discussions should not be included in recordings without explicit consent.</p>
      <h3>8. Intellectual property</h3>
      <p>Workshop content, brand materials and original resources remain the property of their respective owner and may not be commercially reproduced.</p>
      <h3>9. Limitation</h3>
      <p>Participants remain responsible for deciding whether an exercise is appropriate for them. They should pause and seek qualified support if a practice causes distress, pain or worsening symptoms.</p>
      <h3>10. Contact</h3>
      <p>Refund or access requests should be sent to {CONTACT_EMAIL} with payment details.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.warning("Decide the final refund window, gateway-fee treatment and workshop-transfer rules with Naveen Sir before publishing this page.")
