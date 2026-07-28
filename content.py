from config import (
    MENTAL_DETOX_PAYMENT_URL,
    MENTAL_DETOX_SCHEDULE,
    SEXUAL_WELLNESS_PAYMENT_URL,
    SEXUAL_WELLNESS_SCHEDULE,
)

WORKSHOPS = [
    {
        "slug": "mental-detox",
        "eyebrow": "MIND & EMOTIONAL WELLBEING",
        "title": "Mental Detox Using Yoga & Spirituality",
        "short_title": "Mental Detox",
        "price": "₹499",
        "duration": "2 live days",
        "audience": "Adults, students and working professionals",
        "schedule": MENTAL_DETOX_SCHEDULE,
        "description": (
            "A grounded two-day reset for people dealing with mental clutter, "
            "overthinking and emotional exhaustion. Learn practical psychology, "
            "breathwork, gentle yoga and reflective spiritual practices."
        ),
        "outcomes": [
            "Understand triggers behind mental overload",
            "Learn calming breathwork and simple yoga routines",
            "Build a realistic daily mind-reset practice",
            "Use reflection tools to manage overthinking",
            "Participate in a guided live Q&A",
        ],
        "payment_url": MENTAL_DETOX_PAYMENT_URL,
        "tone": "sage",
        "age_note": "Suitable for adults aged 18+. This is an educational workshop.",
    },
    {
        "slug": "sexual-wellness",
        "eyebrow": "INTIMACY & HOLISTIC WELLBEING",
        "title": "Sexual Wellness Through Indic Practices",
        "short_title": "Sexual Wellness",
        "price": "₹599",
        "duration": "2 live days",
        "audience": "Adults seeking respectful, informed guidance",
        "schedule": SEXUAL_WELLNESS_SCHEDULE,
        "description": (
            "A confidential and non-judgmental workshop exploring intimate wellbeing, "
            "mind-body awareness, communication and selected Indic perspectives—without "
            "shame, sensationalism or unrealistic promises."
        ),
        "outcomes": [
            "Separate common myths from responsible wellness guidance",
            "Understand the mind-body link in intimate wellbeing",
            "Explore emotional connection and healthy communication",
            "Learn reflective yogic lifestyle practices",
            "Submit questions privately before the live session",
        ],
        "payment_url": SEXUAL_WELLNESS_PAYMENT_URL,
        "tone": "clay",
        "age_note": "Strictly for adults aged 18+. Educational, non-explicit and confidential.",
    },
]

EXPERT_FACTS = [
    ("12+", "Years of professional experience"),
    ("250+", "Mental health and wellbeing workshops"),
    ("CBT", "Practitioner and workshop expert"),
    ("APA", "Member, American Psychological Association"),
]

FAQS = [
    (
        "Are these workshops therapy or medical treatment?",
        "No. They are educational wellness workshops. They do not replace diagnosis, psychotherapy, psychiatric care, medical treatment or emergency support.",
    ),
    (
        "Will the sessions be live?",
        "Yes. The first version is designed as a two-day live online workshop. Final dates, session length and joining details will be shared before each cohort.",
    ),
    (
        "Can I ask a sensitive question privately?",
        "Yes. Participants can submit questions through a private form. Identifying details should be avoided unless necessary, and group discussion will remain respectful.",
    ),
    (
        "Who can join the sexual wellness workshop?",
        "Adults aged 18 or above. The workshop is educational, non-explicit and intended for people seeking responsible information and reflective practices.",
    ),
    (
        "Will a recording be provided?",
        "Recording availability will be stated for each cohort. Sensitive participant discussions should not be recorded without explicit consent.",
    ),
    (
        "What language will be used?",
        "The workshop can be delivered in simple English and Hindi. Update this answer once the final language format is confirmed.",
    ),
]

BLOG_POSTS = [
    {
        "category": "Mental clarity",
        "title": "A five-minute pause for an overloaded mind",
        "excerpt": "A simple grounding sequence using breath, posture and observation—without forcing the mind to become blank.",
        "read_time": "4 min read",
    },
    {
        "category": "Emotional wellbeing",
        "title": "Overthinking or problem-solving: how to notice the difference",
        "excerpt": "Healthy reflection moves toward a decision. Rumination often repeats the same fear. Here are signs that help separate the two.",
        "read_time": "6 min read",
    },
    {
        "category": "Intimate wellbeing",
        "title": "Why respectful communication matters more than performance myths",
        "excerpt": "A responsible view of sexual wellness begins with safety, consent, communication and realistic expectations.",
        "read_time": "5 min read",
    },
]
