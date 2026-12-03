# TMP Wellness — Streamlit Website

A polished multipage prototype for Naveen Kumar Mandhotra's live wellness workshops.

## Included pages

- Home
- Workshops
- About Naveen Sir
- Resources & Blog
- Contact
- Privacy Policy
- Terms and Refund Policy
- Medical and Wellness Disclaimer

## Project structure

```text
TMP_Wellness_Streamlit/
├── app.py
├── config.py
├── content.py
├── requirements.txt
├── .streamlit/
│   └── config.toml
├── assets/
│   ├── naveen_portrait.jpg
│   └── naveen_profile_card.jpeg
├── components/
│   ├── styles.py
│   └── ui.py
└── views/
    ├── home.py
    ├── workshops.py
    ├── about.py
    ├── resources.py
    ├── contact.py
    ├── privacy.py
    ├── terms.py
    └── disclaimer.py
```

## Run locally

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

macOS / Linux:

```bash
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Before publishing

Open `config.py` and replace:

- Email and phone number
- WhatsApp number
- Razorpay Payment Page links
- Social links
- Workshop dates
- Private-question form

Any link in `config.py` that still contains `replace-` appears on the site as a disabled "opening soon" button, so visitors never land on a placeholder page.

Also verify:

- Naveen Sir's exact professional designation and current institutional role
- Permission to publish his photograph and credentials
- APA membership wording
- Final refund policy: refund window, payment-gateway fee treatment and cohort-transfer rules
- Privacy/data-retention process, including how private-question responses are stored and deleted
- Legal review of the Privacy, Terms and Disclaimer pages for the actual business entity, the tools used and applicable Indian data-protection requirements (the current text is a starter draft, not legal advice)
- Whether recordings will be provided
- Final session language, duration and participant limit

## Forms

The site has no backend, so the contact form and the checklist sign-up don't store anything. After a visitor submits, they get buttons that open WhatsApp or their email app with their message already filled in, and they send it themselves. To collect submissions automatically, connect the forms to Tally, Google Sheets or a CRM.

## Copy and advertising guidelines

Don't use phrases such as "cure anxiety", "treat depression", "fix erectile dysfunction" or "guaranteed healing" on the site, in posts or in ads unless a legally authorised clinical service and evidence support the exact claim.

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository and upload the entire folder.
2. Sign in to Streamlit Community Cloud.
3. Choose **Create app** and select the repository.
4. Set the entrypoint file to `app.py`.
5. Deploy.

`requirements.txt` is already included. It pins Streamlit to 1.68.x, the version the site was last tested on; the app relies on top navigation (`st.navigation`), `st.tabs(default=...)` and the `width` option on buttons and images. Test locally before raising the pin.

## Production recommendation

Streamlit is suitable for a fast MVP and demand test. Once payments, automated emails, analytics, SEO, lead capture and content publishing become important, consider moving the public marketing site to WordPress, Framer or Next.js while retaining Streamlit for internal dashboards or participant tools.
