import streamlit as st
from collections import defaultdict

st.set_page_config(page_title="Smart Question Review", page_icon="📘", layout="centered")

QUESTIONS = [
    {
        "question": "Which language is widely used in AI and machine learning?",
        "options": ["HTML", "Python", "CSS", "XML"],
        "answer": "Python",
        "topic": "Programming",
        "explanation": "Python has widely used libraries for data analysis, machine learning, and AI."
    },
    {
        "question": "What does CPU stand for?",
        "options": ["Central Processing Unit", "Computer Personal Unit",
                    "Central Program Utility", "Control Processing User"],
        "answer": "Central Processing Unit",
        "topic": "Computer Basics",
        "explanation": "The CPU executes instructions and performs core processing tasks."
    },
    {
        "question": "Which data structure follows FIFO?",
        "options": ["Stack", "Queue", "Tree", "Graph"],
        "answer": "Queue",
        "topic": "DSA",
        "explanation": "FIFO means First In, First Out. A queue removes items in the order they were added."
    },
    {
        "question": "Which loop checks its condition before each iteration?",
        "options": ["while loop", "do-while loop", "None", "Both always execute once"],
        "answer": "while loop",
        "topic": "Programming",
        "explanation": "A while loop checks its condition before executing the loop body."
    },
    {
        "question": "Which data structure uses LIFO?",
        "options": ["Queue", "Array", "Stack", "Linked list"],
        "answer": "Stack",
        "topic": "DSA",
        "explanation": "LIFO means Last In, First Out. The most recently added stack item is removed first."
    }
]

st.title("📘 Smart Question Review")
st.caption("A small prototype for reviewing quiz mistakes and finding topics to practise.")

if "submitted" not in st.session_state:
    st.session_state.submitted = False

if not st.session_state.submitted:
    with st.form("quiz"):
        st.subheader("Take the sample quiz")
        answers = {}
        for i, q in enumerate(QUESTIONS):
            st.markdown(f"**Q{i+1}. {q['question']}**")
            answers[str(i)] = st.radio(
                "Choose one answer",
                q["options"],
                key=f"answer_{i}",
                label_visibility="collapsed"
            )
        submitted = st.form_submit_button("Submit answers", use_container_width=True)
    if submitted:
        st.session_state.answers = answers
        st.session_state.submitted = True
        st.rerun()
else:
    answers = st.session_state.answers
    correct_count = sum(
        answers[str(i)] == q["answer"] for i, q in enumerate(QUESTIONS)
    )
    accuracy = correct_count / len(QUESTIONS) * 100

    st.subheader("Your result")
    c1, c2 = st.columns(2)
    c1.metric("Score", f"{correct_count}/{len(QUESTIONS)}")
    c2.metric("Accuracy", f"{accuracy:.0f}%")
    st.progress(int(accuracy))

    topic_stats = defaultdict(lambda: {"wrong": 0, "total": 0})
    st.subheader("Answer review")
    for i, q in enumerate(QUESTIONS):
        chosen = answers[str(i)]
        is_correct = chosen == q["answer"]
        topic_stats[q["topic"]]["total"] += 1
        if not is_correct:
            topic_stats[q["topic"]]["wrong"] += 1

        with st.expander(f"Q{i+1}. {q['question']} — {'Correct' if is_correct else 'Review needed'}"):
            st.write(f"**Your answer:** {chosen}")
            st.write(f"**Correct answer:** {q['answer']}")
            st.write(f"**Topic:** {q['topic']}")
            st.info(q["explanation"] if not is_correct else "Good work! You selected the correct answer.")

    st.subheader("Topics to practise")
    weak_topics = [
        (topic, stats["wrong"], stats["total"])
        for topic, stats in topic_stats.items() if stats["wrong"] > 0
    ]
    if weak_topics:
        for topic, wrong, total in sorted(weak_topics, key=lambda x: x[1], reverse=True):
            st.warning(f"{topic}: {wrong} answer(s) to review out of {total}.")
    else:
        st.success("No incorrect answers in this attempt. Great work!")

    if st.button("Try quiz again", use_container_width=True):
        st.session_state.submitted = False
        st.session_state.pop("answers", None)
        st.rerun()

st.divider()
st.caption("Prototype note: sample questions and explanations are included for demonstration. This is not yet integrated with EduAid.")
