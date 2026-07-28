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

Also verify:

- Naveen Sir's exact professional designation and current institutional role
- Permission to publish his photograph and credentials
- APA membership wording
- Final refund policy
- Privacy/data-retention process
- Whether recordings will be provided
- Final session language, duration and participant limit

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository and upload the entire folder.
2. Sign in to Streamlit Community Cloud.
3. Choose **Create app** and select the repository.
4. Set the entrypoint file to `app.py`.
5. Deploy.

`requirements.txt` is already included. The app uses `st.Page` and `st.navigation` for top navigation, so keep Streamlit 1.60 or later.

## Production recommendation

Streamlit is suitable for a fast MVP and demand test. Once payments, automated emails, analytics, SEO, lead capture and content publishing become important, consider moving the public marketing site to WordPress, Framer or Next.js while retaining Streamlit for internal dashboards or participant tools.
