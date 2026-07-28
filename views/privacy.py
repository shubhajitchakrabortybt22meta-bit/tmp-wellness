import streamlit as st

from components.ui import render_legal_intro
from config import CONTACT_EMAIL, SITE_NAME

render_legal_intro(
    "Privacy Policy",
    "29 July 2026",
    "This starter policy explains the intended data practices for the TMP Wellness prototype. It must be reviewed and adapted before launch.",
)

st.markdown(
    f"""
    <div class="legal-box">
      <h3>1. Information we may collect</h3>
      <ul><li>Name, email address and phone number.</li><li>Workshop selection and payment confirmation.</li><li>Messages, enquiries and voluntarily submitted questions.</li><li>Basic technical information supplied by hosting and analytics providers.</li></ul>
      <h3>2. How information may be used</h3>
      <ul><li>To process registrations and share joining instructions.</li><li>To respond to enquiries and provide requested resources.</li><li>To maintain safety, prevent misuse and meet legal obligations.</li><li>To send updates only where the participant has consented.</li></ul>
      <h3>3. Sensitive questions</h3>
      <p>Participants should avoid unnecessary identifying details when submitting sensitive questions. TMP Wellness should define a retention and deletion period before collecting such information.</p>
      <h3>4. Payments</h3>
      <p>Payments may be processed by a third-party gateway such as Razorpay. TMP Wellness should not store complete card, UPI PIN or banking credentials.</p>
      <h3>5. Sharing</h3>
      <p>Personal information should not be sold. It may be shared with service providers only when needed for hosting, payments, email, session delivery or legal compliance.</p>
      <h3>6. Data security and retention</h3>
      <p>Reasonable safeguards should be used, but no internet system is completely secure. Personal information should be retained only for a documented business, safety or legal purpose.</p>
      <h3>7. Your choices</h3>
      <p>Users may request access, correction or deletion where applicable by contacting {CONTACT_EMAIL}.</p>
      <h3>8. Children</h3>
      <p>The listed workshops are intended for adults aged 18 or above. The service should not knowingly collect workshop registrations from children.</p>
      <h3>9. Updates</h3>
      <p>This policy may change as the service, technology or legal requirements evolve. The updated date should be revised whenever material changes are made.</p>
      <h3>10. Contact</h3>
      <p>Privacy questions can be sent to {CONTACT_EMAIL}.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.warning("This is a practical starter draft, not legal advice. Have the final policy reviewed for the actual business entity, tools used and applicable Indian data-protection requirements.")
