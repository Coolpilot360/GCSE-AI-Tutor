
import streamlit as st
import time
import json
import pandas as pd
from datetime import datetime, timedelta
from pathlib import Path


# =======================================
# PAGE CONFIGURATION
# =======================================

st.set_page_config(
    page_title="Axiom | GCSE Maths",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =======================================
# LOAD GCSE CURRICULUM
# =======================================

CURRICULUM_FILE = Path(__file__).parent / "curriculum.json"

with open(CURRICULUM_FILE, "r", encoding="utf-8") as file:
    CURRICULUM = json.load(file)

TOPICS = CURRICULUM["topics"]


# =======================================
# QUESTION BANK
# =======================================

QUESTIONS = {
    "Expanding brackets": [
        {
            "question": "Expand 3(x + 4).",
            "answer": "3x+12",
            "hint": "Multiply everything inside the brackets by 3.",
            "explanation": "3 × x = 3x and 3 × 4 = 12. Therefore, the answer is 3x + 12."
        },
        {
            "question": "Expand 5(x + 2).",
            "answer": "5x+10",
            "hint": "Multiply both terms inside the brackets by 5.",
            "explanation": "5 × x = 5x and 5 × 2 = 10. Answer: 5x + 10."
        }
    ],
    "Collecting like terms": [
        {
            "question": "Simplify 4x + 3x - 2.",
            "answer": "7x-2",
            "hint": "Combine the terms containing x. Keep the constant separate.",
            "explanation": "4x + 3x = 7x. The -2 stays unchanged. Answer: 7x - 2."
        }
    ],
    "Solving equations": [
        {
            "question": "Solve 2x + 5 = 17.",
            "answer": "6",
            "hint": "First subtract 5 from both sides.",
            "explanation": "2x = 12. Divide both sides by 2. Therefore x = 6."
        }
    ],
    "Percentages": [
        {
            "question": "Calculate 15% of 200.",
            "answer": "30",
            "hint": "Find 10% and 5% separately, then add them.",
            "explanation": "10% of 200 = 20. 5% = 10. Total = 30."
        }
    ],
    "Simplifying ratios": [
        {
            "question": "Simplify the ratio 12:18.",
            "answer": "2:3",
            "hint": "Divide both numbers by their highest common factor.",
            "explanation": "Both numbers divide by 6. Answer: 2:3."
        }
    ],
    "Angles": [
        {
            "question": "Two angles on a straight line are 125° and x°. Find x.",
            "answer": "55",
            "hint": "Angles on a straight line add up to 180°.",
            "explanation": "180 - 125 = 55°. Therefore x = 55°."
        }
    ]
}


# =======================================
# SESSION STATE
# =======================================

defaults = {
    "attempts": [],
    "completed": [],
    "tutor_messages": [
        {
            "role": "assistant",
            "content": "Welcome to Axiom! What Maths topic would you like help with today?"
        }
    ],
    "lesson_index": 0,
    "lesson_feedback": None,
    "test_active": False,
    "test_questions": [],
    "test_answers": {},
    "test_deadline": None,
    "test_finished": False,
    "test_score": 0,
    "daily_goal": 10,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =======================================
# GLOBAL STYLING AND ANIMATIONS
# =======================================

st.markdown("""
<style>

/* Main application */

.stApp {
    background: #0b1020;
    color: #f4f6ff;
}

[data-testid="stMainBlockContainer"] {
    animation: pageFade 0.4s ease-out;
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Page transition */

@keyframes pageFade {
    from {
        opacity: 0;
        transform: translateY(9px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #10192c;
    border-right: 1px solid #263653;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.8rem;
}

[data-testid="stSidebar"] h1 {
    color: #ffffff;
    font-size: 1.8rem;
    letter-spacing: -1px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] > div {
    gap: 7px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: transparent;
    border-radius: 11px;
    padding: 12px 14px;
    transition: background 0.2s ease, transform 0.2s ease;
    border: 1px solid transparent;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #202d48;
    transform: translateX(4px);
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
    background: linear-gradient(100deg, #33265e, #24294e);
    border: 1px solid #6650a9;
    color: #ffffff;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label p {
    font-weight: 600;
    font-size: 0.95rem;
}

/* Hide radio circles */

[data-testid="stSidebar"] [data-testid="stRadio"] input {
    display: none;
}

/* Hero section */

.hero {
    padding: 35px;
    border-radius: 20px;
    background: linear-gradient(120deg, #192b4c, #38265e);
    border: 1px solid #465174;
    margin-bottom: 25px;
    animation: heroAppear 0.55s ease-out;
}

@keyframes heroAppear {
    from {
        opacity: 0;
        transform: translateY(15px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.hero h1 {
    font-size: 2.5rem;
    font-weight: 750;
    color: white;
    margin-bottom: 8px;
}

.hero p {
    color: #c3cce0;
    font-size: 1.08rem;
    margin-bottom: 0;
}

/* General typography */

h1, h2, h3 {
    color: #f7f8ff;
    letter-spacing: -0.5px;
}

.muted {
    color: #aebbd3;
}

/* Metric cards */

[data-testid="stMetric"] {
    background: #151f35;
    border: 1px solid #293955;
    border-radius: 15px;
    padding: 19px;
    transition: transform 0.25s ease, border-color 0.25s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    border-color: #8065cf;
}

[data-testid="stMetricValue"] {
    color: #c4b5fd;
    font-weight: 750;
}

[data-testid="stMetricLabel"] {
    color: #aebbd3;
}

/* Buttons */

div.stButton > button {
    border-radius: 11px;
    min-height: 43px;
    font-weight: 600;
    border: 1px solid #465174;
    background: #1b2943;
    color: white;
    transition: all 0.2s ease;
}

div.stButton > button:hover {
    background: #38265e;
    border-color: #a78bfa;
    transform: translateY(-2px);
    box-shadow: 0 5px 18px rgba(139, 92, 246, 0.18);
}

div.stButton > button:active {
    transform: scale(0.98);
}

/* Inputs */

.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    background: #151f35;
    border-radius: 10px;
}

/* Containers and cards */

[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #293955;
    border-radius: 15px;
    transition: border-color 0.2s ease, transform 0.2s ease;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: #6650a9;
}

/* Dividers */

hr {
    border-color: #293955;
}

/* Progress bars */

.stProgress > div > div > div {
    background: linear-gradient(90deg, #7656d6, #b49aff);
    border-radius: 20px;
}

.stProgress > div > div {
    background: #202d48;
    border-radius: 20px;
}

/* Chat */

[data-testid="stChatMessage"] {
    background: #151f35;
    border: 1px solid #293955;
    border-radius: 13px;
    padding: 12px;
    margin-bottom: 10px;
}

/* Captions */

.stCaption {
    color: #9caac4;
}

/* Reduce animation for users who prefer it */

@media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
    }
}

</style>
""", unsafe_allow_html=True)


# =======================================
# SIDEBAR NAVIGATION
# =======================================

PAGES = [
    "Dashboard",
    "Learn",
    "AI Tutor",
    "Assessments",
    "My Progress"
]

PAGE_ICONS = {
    "Dashboard": "⌂",
    "Learn": "▤",
    "AI Tutor": "✦",
    "Assessments": "✓",
    "My Progress": "↗"
}

with st.sidebar:

    st.markdown("# ✦ AXIOM")
    st.caption("YOUR PERSONAL LEARNING PLATFORM")

    st.markdown("---")

    st.markdown(
        "<p style='color:#8797b5;font-size:0.72rem;"
        "font-weight:700;letter-spacing:1.5px;'>WORKSPACE</p>",
        unsafe_allow_html=True
    )

    selected_page = st.radio(
        "Navigation",
        PAGES,
        format_func=lambda p: f"{PAGE_ICONS[p]}     {p}",
        label_visibility="collapsed",
        key="main_navigation"
    )

    page = selected_page

    st.markdown("---")

    st.markdown("### GCSE Mathematics")
    st.caption("AQA | Specification 8300")

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div style="
            background:#18253d;
            border:1px solid #30415f;
            border-radius:12px;
            padding:14px;
        ">
            <p style="color:#c4b5fd;font-weight:700;margin-bottom:5px;">
                ✦ Your learning journey
            </p>
            <p style="color:#9eacc5;font-size:0.83rem;margin:0;">
                Build your understanding, one objective at a time.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)
    st.caption("AXIOM • DEVELOPMENT PREVIEW")


# =======================================
# PAGE HEADER
# =======================================

st.markdown(
    """
    <p style="
        color:#a78bfa;
        font-size:0.75rem;
        font-weight:800;
        letter-spacing:2px;
        margin-bottom:5px;
    ">
        AXIOM LEARNING
    </p>
    """,
    unsafe_allow_html=True
)

def navigate_to(page_name):
    st.session_state.main_navigation = page_name
# =======================================
# DASHBOARD
# =======================================


if page == "Dashboard":

    # Personalised greeting
    hour = datetime.now().hour

    if hour < 12:
        greeting = "Good morning"
    elif hour < 18:
        greeting = "Good afternoon"
    else:
        greeting = "Good evening"

    st.markdown(f"""
    <div class="hero">
        <h1>{greeting}.</h1>
        <p>Ready to make some progress today?</p>
    </div>
    """, unsafe_allow_html=True)

    # Overall statistics
    total = len(st.session_state.attempts)

    correct = sum(
        a["correct"] for a in st.session_state.attempts
    )

    accuracy = round(correct / total * 100) if total else 0

    c1, c2, c3 = st.columns(3)

    c1.metric("Questions attempted", total)
    c2.metric("Overall accuracy", f"{accuracy}%")
    c3.metric("Lessons completed", len(st.session_state.completed))

    st.markdown("<br>", unsafe_allow_html=True)

    # Daily learning goal
    st.markdown("## Your daily goal")

    st.caption("Build consistency through regular practice.")

    daily_goal = st.slider(
        "Questions to complete today",
        min_value=3,
        max_value=30,
        step=1,
        key="daily_goal"
    )

    today = datetime.now().date()

    today_attempts = []

    for attempt in st.session_state.attempts:

        timestamp = attempt.get("timestamp")

        if timestamp:
            attempt_date = datetime.fromisoformat(timestamp).date()

            if attempt_date == today:
                today_attempts.append(attempt)

    completed_today = len(today_attempts)

    goal_progress = min(completed_today / daily_goal, 1.0)

    st.progress(goal_progress)

    st.markdown(
        f"**{completed_today} / {daily_goal} questions completed today**"
    )

    if completed_today >= daily_goal:
        st.success("Daily goal achieved! Excellent work.")
    else:
        remaining = daily_goal - completed_today
        st.caption(f"{remaining} more questions to reach your daily goal.")

    st.divider()

    # Weekly activity
    st.markdown("## Your weekly activity")

    st.caption("Your question activity over the last seven days.")

    dates = [
        today - timedelta(days=i)
        for i in range(6, -1, -1)
    ]

    weekly_counts = {day: 0 for day in dates}

    for attempt in st.session_state.attempts:

        timestamp = attempt.get("timestamp")

        if timestamp:
            attempt_date = datetime.fromisoformat(timestamp).date()

            if attempt_date in weekly_counts:
                weekly_counts[attempt_date] += 1

    chart_data = pd.DataFrame({
        "Day": [day.strftime("%a") for day in dates],
        "Questions": [weekly_counts[day] for day in dates]
    })

    st.bar_chart(
        chart_data.set_index("Day"),
        y="Questions",
        color="#9475e8"
    )

    st.divider()

    # Recent activity and recommendations
    st.markdown("## Your learning workspace")

    left, right = st.columns(2)

    with left:

        with st.container(border=True):

            st.markdown("### Recently practised")

            if st.session_state.attempts:

                latest_topic = st.session_state.attempts[-1]["topic"]

                st.markdown(f"**{latest_topic}**")

                st.caption("Your most recently practised topic.")

            else:

                st.write("No topics practised yet.")

                st.caption("Complete an assessment to get started.")

            st.button(
    "Explore lessons",
    key="dashboard_learn",
    use_container_width=True,
    on_click=navigate_to,
    args=("Learn",)
)

    with right:

        with st.container(border=True):

            st.markdown("### Recommended next topic")

            topic_results = {}

            for attempt in st.session_state.attempts:

                topic_results.setdefault(
                    attempt["topic"], []
                ).append(attempt["correct"])

            if topic_results:

                topic_accuracy = {
                    topic: sum(results) / len(results)
                    for topic, results in topic_results.items()
                }

                recommended_topic = min(
                    topic_accuracy,
                    key=topic_accuracy.get
                )

                recommended_accuracy = round(
                    topic_accuracy[recommended_topic] * 100
                )

                st.markdown(f"**{recommended_topic}**")

                st.caption(
                    f"Your current accuracy is {recommended_accuracy}%. "
                    "Consider practising this topic again."
                )

            else:

                st.write("Start with any GCSE Maths topic.")

                st.caption(
                    "We'll recommend topics once you've completed some questions."
                )

            st.button(
    "Open AI Tutor",
    key="dashboard_tutor",
    use_container_width=True,
    on_click=navigate_to,
    args=("AI Tutor",)
)

    st.divider()

    st.markdown("### Keep building your knowledge")

    st.write(
        "Small amounts of consistent practice can make a big difference. "
        "Work through your learning objectives, identify weaknesses "
        "and build towards exam confidence."
    )


# =======================================
# QUESTION-LED LEARNING
# =======================================

elif page == "Learn":

    st.title("GCSE Mathematics")
    st.caption("Your complete AQA GCSE Mathematics learning journey.")

    st.markdown("## Explore the curriculum")

    topic_names = [topic["name"] for topic in TOPICS]

    selected_topic_name = st.selectbox(
        "Choose a subject area",
        topic_names
    )

    selected_topic = next(
        topic for topic in TOPICS
        if topic["name"] == selected_topic_name
    )

    sections = selected_topic["sections"]

    selected_section_name = st.selectbox(
        "Choose a topic",
        [section["name"] for section in sections]
    )

    selected_section = next(
        section for section in sections
        if section["name"] == selected_section_name
    )

    st.divider()

    st.markdown(f"### {selected_section['name']}")

    st.write(
        "Explore the individual learning objectives "
        "that make up this part of your GCSE course."
    )

    objectives = selected_section["objectives"]

    selected_objective_id = st.selectbox(
        "Choose a learning objective",
        [obj["id"] for obj in objectives],
        format_func=lambda objective_id: next(
            obj["title"]
            for obj in objectives
            if obj["id"] == objective_id
        )
    )

    selected_objective = next(
        obj for obj in objectives
        if obj["id"] == selected_objective_id
    )

    st.divider()

    st.markdown(
        f"## {selected_objective['id']} – "
        f"{selected_objective['title']}"
    )

    st.caption(
        f"AQA specification reference: {selected_objective['id']}"
    )

    st.markdown("### What you need to learn")

    for point in selected_objective.get("basic_foundation", []):
        st.markdown(f"- {point}")

    for point in selected_objective.get("additional_foundation", []):
        st.markdown(f"- {point}")

    for point in selected_objective.get("higher_only", []):
        st.markdown(f"- {point}")

    notes = selected_objective.get("notes", [])

    if notes:
        with st.expander("Additional specification notes"):
            for note in notes:
                st.write(f"- {note}")

    st.divider()

    st.markdown("### Lesson development")

    st.info(
        "This learning objective has been added to the curriculum. "
        "Its interactive lessons, worked examples and practice "
        "questions will be developed and checked next."
    )

    status = selected_objective.get("status", "planned")

    st.caption(f"Development status: {status.title()}")

    st.progress(
        0.0 if status == "planned" else 0.5
    )

    st.markdown("### Your learning journey")

    st.write(
        "Our aim is to take you from understanding the fundamentals "
        "to confidently answering challenging GCSE exam questions."
    )


# =======================================
# AI TUTOR
# =======================================

elif page == "AI Tutor":

    st.title("Your AI Maths Tutor")

    st.caption(
        "Ask questions, request explanations and work through problems."
    )

    for message in st.session_state.tutor_messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input(
        "Ask your Maths tutor anything..."
    )

    if prompt:

        st.session_state.tutor_messages.append({
            "role": "user",
            "content": prompt
        })

        st.session_state.tutor_messages.append({
            "role": "assistant",
            "content": (
                "Your question has been received! "
                "The AI connection is our next development milestone. "
                "We'll connect the actual tutor so it can explain "
                "concepts and adapt to your understanding."
            )
        })

        st.rerun()


# =======================================
# TIMED ASSESSMENTS
# =======================================

elif page == "Assessments":

    st.title("Timed assessments")

    st.write(
        "Test your knowledge under exam-style time conditions."
    )

    if not st.session_state.test_active and not st.session_state.test_finished:

        st.subheader("Start an assessment")

        duration = st.selectbox(
            "Time allowed",
            [5, 10, 15],
            format_func=lambda x: f"{x} minutes"
        )

        st.write("A short assessment covering our current question bank.")

        if st.button("Start timed test", type="primary"):

            test_questions = []

            for topic, questions in QUESTIONS.items():
                for q in questions:
                    test_questions.append({
                        "topic": topic,
                        "question": q["question"],
                        "answer": q["answer"]
                    })

            st.session_state.test_questions = test_questions
            st.session_state.test_answers = {}
            st.session_state.test_deadline = time.time() + duration * 60
            st.session_state.test_active = True
            st.session_state.test_finished = False
            st.session_state.test_score = 0

            st.rerun()

    if st.session_state.test_active:

        @st.fragment(run_every="1s")
        def countdown():

            remaining = max(
                0,
                int(st.session_state.test_deadline - time.time())
            )

            minutes, seconds = divmod(remaining, 60)

            st.metric(
                "Time remaining",
                f"{minutes:02d}:{seconds:02d}"
            )

            if remaining <= 0:
                st.session_state.test_active = False
                st.session_state.test_finished = True
                st.rerun()

        countdown()

        with st.form("assessment_form"):

            st.subheader("Assessment questions")

            for i, q in enumerate(st.session_state.test_questions):

                st.markdown(f"**Question {i + 1} – {q['topic']}**")
                st.write(q["question"])

                st.text_input(
                    "Your answer",
                    key=f"test_{i}"
                )

            submitted = st.form_submit_button(
                "Submit assessment"
            )

        if submitted:

            score = 0

            for i, q in enumerate(st.session_state.test_questions):

                user_answer = st.session_state.get(f"test_{i}", "")

                normalised_answer = user_answer.lower().replace(" ", "")
                correct_answer = q["answer"].lower().replace(" ", "")

                is_correct = normalised_answer == correct_answer

                if is_correct:
                    score += 1

                st.session_state.attempts.append({
    "topic": q["topic"],
    "correct": is_correct,
    "timestamp": datetime.now().isoformat(timespec="seconds")
})

            st.session_state.test_score = score
            st.session_state.test_active = False
            st.session_state.test_finished = True

            st.rerun()

    if st.session_state.test_finished:

        st.subheader("Assessment results")

        score = st.session_state.test_score
        total = len(st.session_state.test_questions)

        st.metric("Your score", f"{score}/{total}")

        if total:
            st.progress(score / total)

        st.write(
            "Review your performance and revisit any topics "
            "you found difficult."
        )

        if st.button("Start another assessment"):

            st.session_state.test_active = False
            st.session_state.test_finished = False
            st.session_state.test_questions = []
            st.session_state.test_answers = {}
            st.session_state.test_score = 0

            st.rerun()


# =======================================
# MY PROGRESS
# =======================================

elif page == "My Progress":

    st.title("Your performance")

    if not st.session_state.attempts:

        st.info(
            "Complete some lessons and assessments "
            "to start building your learning profile."
        )

    else:

        topic_results = {}

        for attempt in st.session_state.attempts:

            topic_results.setdefault(
                attempt["topic"], []
            ).append(attempt["correct"])

        overall_total = len(st.session_state.attempts)

        overall_correct = sum(
            attempt["correct"]
            for attempt in st.session_state.attempts
        )

        overall_accuracy = overall_correct / overall_total

        st.markdown("## Overall accuracy")

        st.metric(
            "Questions answered correctly",
            f"{overall_correct}/{overall_total}"
        )

        st.progress(overall_accuracy)

        st.caption(f"{round(overall_accuracy * 100)}% overall accuracy")

        st.divider()

        st.markdown("## Performance by topic")

        for topic, results in topic_results.items():

            accuracy = sum(results) / len(results)

            st.markdown(
                f"**{topic}** – {round(accuracy * 100)}%"
            )

            st.progress(accuracy)

            if accuracy < 0.6:
                st.warning(
                    "Recommendation: revisit this topic and practise more."
                )

            elif accuracy >= 0.8:
                st.success("Strong performance. Keep it up!")


# =======================================
# FOOTER
# =======================================

st.divider()

st.caption(
    "AXIOM | Early development prototype | "
    "AI integration and complete AQA course coverage coming next."
)
