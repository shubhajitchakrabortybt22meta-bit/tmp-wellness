import streamlit as st

from components.ui import mailto_url, safe_whatsapp_button, section_heading
from config import CONTACT_EMAIL, CONTACT_PHONE

st.markdown('<div class="eyebrow">CONTACT TMP WELLNESS</div>', unsafe_allow_html=True)
st.markdown('<h1 class="display-title" style="font-size:clamp(2.7rem,5vw,4.5rem)">Let’s begin with a<br><em>clear conversation.</em></h1>', unsafe_allow_html=True)

left, right = st.columns([0.75, 1.25], gap="large")
with left:
    st.markdown(
        f"""
        <div class="quote-card">
          <h2 style="color:white">Workshop enquiries</h2>
          <p>For individual registrations, institutional workshops, corporate programmes or collaboration proposals.</p>
          <p><strong>Email</strong><br>{CONTACT_EMAIL}</p>
          <p><strong>Phone / WhatsApp</strong><br>{CONTACT_PHONE}</p>
          <p style="font-size:.8rem">Response target: within two working days.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")
    safe_whatsapp_button("Message on WhatsApp", "Hello TMP Wellness, I would like to know more about your workshops.", key="contact-wa")
with right:
    with st.form("contact_form"):
        st.markdown("### Send an enquiry")
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Full name *")
            email = st.text_input("Email *")
        with c2:
            phone = st.text_input("Phone / WhatsApp")
            inquiry_type = st.selectbox("Enquiry type", ["Workshop registration", "Institutional workshop", "Corporate programme", "Media / collaboration", "Other"])
        message = st.text_area("How can we help? *", height=150)
        consent = st.checkbox("I consent to TMP Wellness using these details to respond to this enquiry.")
        submitted = st.form_submit_button("Send enquiry", type="primary", width="stretch")
    if submitted:
        if not name.strip() or "@" not in email or not message.strip() or not consent:
            st.error("Please complete the required fields and confirm consent.")
        else:
            # The site has no backend, so the visitor sends the filled-in
            # enquiry themselves through WhatsApp or their email app.
            enquiry = (
                f"Hello TMP Wellness, I have an enquiry ({inquiry_type}).\n\n"
                f"{message.strip()}\n\n"
                f"Name: {name.strip()}\n"
                f"Email: {email.strip()}"
            )
            if phone.strip():
                enquiry += f"\nPhone: {phone.strip()}"
            st.success("Almost done: choose how to send your enquiry. Your message is already filled in.")
            wa_col, mail_col = st.columns(2)
            with wa_col:
                safe_whatsapp_button("Send on WhatsApp", enquiry, primary=True, key="contact-send-wa")
            with mail_col:
                st.link_button("Send by email", mailto_url(f"Enquiry: {inquiry_type}", enquiry), width="stretch", key="contact-send-mail")

section_heading("URGENT SUPPORT", "This website is not an emergency service.")
st.error("If you or someone else may be in immediate danger, contact local emergency services or a qualified crisis-support provider. Do not wait for a response from this website.")
