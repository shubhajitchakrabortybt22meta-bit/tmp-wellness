import streamlit as st

from components.ui import (
    render_feature,
    render_metric_grid,
    render_portrait,
    render_workshop_card,
    safe_link_button,
    section_heading,
)
from content import EXPERT_FACTS, FAQS, WORKSHOPS


left, right = st.columns(
    [1.12, 0.88],
    gap="large",
    vertical_alignment="center",
)

with left:
    st.markdown(
        '<div class="eyebrow">'
        'LIVE WELLNESS WORKSHOPS'
        '</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<h1 class="display-title">'
        'Clarity for the mind.<br>'
        '<em>Wisdom for life.</em>'
        '</h1>',
        unsafe_allow_html=True,
    )

    st.markdown(
        (
            '<p class="hero-copy">'
            'TMP Wellness brings psychology-informed guidance, '
            'gentle yogic practices and responsible Indic '
            'perspectives into practical two-day workshops '
            'you can use in everyday life.'
            '</p>'

            '<div class="pill-row">'
            '<span class="pill">'
            'Live &amp; interactive'
            '</span>'

            '<span class="pill">'
            'Simple English + Hindi'
            '</span>'

            '<span class="pill">'
            'Private questions'
            '</span>'

            '<span class="pill">'
            'Adults 18+'
            '</span>'
            '</div>'
        ),
        unsafe_allow_html=True,
    )

    button_left, button_right = st.columns(2)

    with button_left:
        if st.button(
            "Explore workshops",
            type="primary",
            use_container_width=True,
        ):
            st.switch_page(
                "views/workshops.py"
            )

    with button_right:
        if st.button(
            "Meet Mr. Naveen Kumar",
            use_container_width=True,
        ):
            st.switch_page(
                "views/about.py"
            )

    st.markdown(
        '<p class="microcopy">'
        'Educational workshops. Not therapy, '
        'medical diagnosis or emergency care.'
        '</p>',
        unsafe_allow_html=True,
    )

with right:
    render_portrait()


render_metric_grid(
    EXPERT_FACTS
)


section_heading(
    "CURRENT PROGRAMMES",
    (
        "Two focused workshops. "
        "Practical learning. "
        "Respectful guidance."
    ),
    (
        "Start with the area that matters most to you today. "
        "Both programmes are live, affordable and designed "
        "for responsible adult learning."
    ),
)


workshop_columns = st.columns(
    2,
    gap="large",
)

for column, workshop in zip(
    workshop_columns,
    WORKSHOPS,
):
    with column:
        render_workshop_card(
            workshop
        )

        st.write("")

        if st.button(
            (
                f"View "
                f"{workshop['short_title']} "
                f"details"
            ),
            key=(
                f"home-"
                f"{workshop['slug']}"
            ),
            use_container_width=True,
        ):
            st.session_state[
                "selected_workshop"
            ] = workshop["slug"]

            st.switch_page(
                "views/workshops.py"
            )


section_heading(
    "THE TMP APPROACH",
    (
        "Wellness without fear, shame "
        "or exaggerated promises."
    ),
    (
        "The experience is built around clear education, "
        "culturally sensitive reflection and techniques "
        "that can be practised safely in everyday life."
    ),
)


features = [
    (
        "01",
        "Psychology-informed",
        (
            "Ideas are explained through mental health, "
            "behaviour and CBT-informed perspectives."
        ),
    ),
    (
        "02",
        "Practice-led",
        (
            "Participants learn through breathwork, "
            "reflection, discussion and simple routines—"
            "not theory alone."
        ),
    ),
    (
        "03",
        "Private & respectful",
        (
            "Sensitive questions can be submitted privately, "
            "and group boundaries are explained before "
            "the session."
        ),
    ),
    (
        "04",
        "Responsible claims",
        (
            "The workshops support learning and wellbeing; "
            "they do not promise cures or replace "
            "professional treatment."
        ),
    ),
]


for feature_row in (
    features[:2],
    features[2:],
):
    feature_columns = st.columns(
        2,
        gap="medium",
    )

    for column, item in zip(
        feature_columns,
        feature_row,
    ):
        with column:
            render_feature(
                *item
            )


section_heading(
    "YOUR FACILITATOR",
    (
        "Guided by experience. "
        "Delivered with empathy."
    ),
)


profile_image, profile_text = st.columns(
    [0.72, 1.28],
    gap="large",
    vertical_alignment="center",
)


with profile_image:
    st.image(
        "assets/naveen_portrait.jpg",
        use_container_width=True,
    )


with profile_text:
    st.markdown(
        (
            '<div class="eyebrow">'
            'MR. NAVEEN KUMAR MANDHOTRA'
            '</div>'

            '<h2 class="section-title">'
            'Consultant Psychologist and '
            'CBT Practitioner'
            '</h2>'

            '<p>'
            'Mr. Naveen Kumar Mandhotra brings more than '
            '12 years of professional experience and has '
            'facilitated 250+ workshops on mental health, '
            'student wellbeing and psychological skills.'
            '</p>'

            '<p>'
            'His workshop style focuses on clear explanations, '
            'practical tools, dignity and open conversation—'
            'especially when the subject is personal or sensitive.'
            '</p>'
        ),
        unsafe_allow_html=True,
    )

    if st.button(
        "Read full professional profile",
        use_container_width=True,
    ):
        st.switch_page(
            "views/about.py"
        )


section_heading(
    "FREQUENTLY ASKED",
    (
        "Questions people usually ask "
        "before joining."
    ),
)


for question, answer in FAQS:
    with st.expander(
        question
    ):
        st.write(
            answer
        )


st.markdown(
    (
        '<div class="cta-band">'

        '<div class="eyebrow" '
        'style="color:#efd8c9">'
        'NEXT LIVE COHORT'
        '</div>'

        '<h2>'
        'Begin with one meaningful weekend.'
        '</h2>'

        '<p>'
        'Choose your workshop, reserve your seat and '
        'receive the session instructions through email '
        'or WhatsApp after confirmation.'
        '</p>'

        '</div>'
    ),
    unsafe_allow_html=True,
)


cta_left, cta_right = st.columns(
    2
)


with cta_left:
    safe_link_button(
        "Reserve Mental Detox · ₹499",
        WORKSHOPS[0]["payment_url"],
        key="home-pay-1",
    )


with cta_right:
    safe_link_button(
        "Reserve Sexual Wellness · ₹599",
        WORKSHOPS[1]["payment_url"],
        key="home-pay-2",
    )