import streamlit as st

from modules.score_prediction import predict_exam_score
from modules.chatbot import get_chat_response
from modules.notes_generator import generate_notes
from modules.quiz_generator import generate_quiz


st.set_page_config(
    page_title="RitMentor AI",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 RitMentor AI")
st.caption("Your Personal AI Learning Assistant")

st.divider()

menu = st.radio(
    "Navigation",
    [
        "Home",
        "AI Chatbot",
        "AI Notes Generator",
        "AI Quiz Generator",
        "Exam Score Prediction"
    ],
    horizontal=True,
    label_visibility="collapsed"
)

st.divider()


# HOME
if menu == "Home":

    st.header("Welcome to RitMentor AI!")
    st.write("Your smart companion for learning and exam preparation.")

    st.info("Explore AI-powered learning tools and predict your exam performance.")


# CHATBOT
elif menu == "AI Chatbot":

    st.header("AI Chatbot")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_input = st.chat_input("Ask your question...")

    if user_input:

        st.session_state.chat_history.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.markdown(user_input)

        try:
            with st.spinner("Thinking..."):

                response = get_chat_response(
                    st.session_state.chat_history
                )

            st.session_state.chat_history.append({
                "role": "assistant",
                "content": response
            })

            with st.chat_message("assistant"):
                st.markdown(response)

        except Exception as e:
            st.error(f"Error: {e}")

    if st.button("Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()


# NOTES GENERATOR
elif menu == "AI Notes Generator":

    st.header("AI Notes Generator")

    topic = st.text_input("Enter Topic")

    level = st.selectbox(
        "Select Student Level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    if st.button("Generate Notes"):

        if topic.strip():

            try:
                with st.spinner("Generating notes..."):

                    notes = generate_notes(topic, level)

                st.subheader("Generated Notes")
                st.markdown(notes)

                st.download_button(
                    "Download Notes",
                    data=notes,
                    file_name="study_notes.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"Error: {e}")

        else:
            st.warning("Please enter a topic.")


# QUIZ GENERATOR
elif menu == "AI Quiz Generator":

    st.header("AI Quiz Generator")

    topic = st.text_input("Enter Quiz Topic")

    number = st.number_input(
        "Number of Questions",
        min_value=1,
        max_value=20,
        value=5
    )

    if st.button("Generate Quiz"):

        if topic.strip():

            try:
                with st.spinner("Generating quiz..."):

                    quiz = generate_quiz(topic, number)

                st.session_state.quiz = quiz
                st.session_state.quiz_answers = {}

            except Exception as e:
                st.error(f"Error: {e}")

        else:
            st.warning("Please enter a topic.")

    if "quiz" in st.session_state:

        st.subheader("Your Quiz")

        questions = st.session_state.quiz["questions"]

        for i, question in enumerate(questions):

            st.write(f"**Q{i+1}. {question['question']}**")

            answer = st.radio(
                "Choose your answer:",
                options=list(question["options"].keys()),
                format_func=lambda x: f"{x}. {question['options'][x]}",
                key=f"question_{i}"
            )

            st.session_state.quiz_answers[i] = answer

        if st.button("Submit Quiz"):

            score = 0

            for i, question in enumerate(questions):

                if st.session_state.quiz_answers.get(i) == question["answer"]:
                    score += 1

            st.success(
                f"Your Score: {score}/{len(questions)}"
            )

            for i, question in enumerate(questions):

                correct = question["answer"]
                selected = st.session_state.quiz_answers.get(i)

                if selected == correct:
                    st.write(f"Q{i+1}: Correct!")

                else:
                    st.write(
                        f"Q{i+1}: Correct answer is {correct}. "
                        f"{question['options'][correct]}"
                    )


# EXAM SCORE PREDICTION
elif menu == "Exam Score Prediction":

    st.header("Exam Score Prediction")

    st.write("Enter student details to predict the expected exam score.")

    with st.form("prediction_form"):

        hours = st.number_input("Hours Studied", 0, 24, 5)
        attendance = st.number_input("Attendance (%)", 0, 100, 80)

        parental = st.selectbox(
            "Parental Involvement",
            ["Low", "Medium", "High"]
        )

        resources = st.selectbox(
            "Access to Resources",
            ["Low", "Medium", "High"]
        )

        extracurricular = st.selectbox(
            "Extracurricular Activities",
            ["Yes", "No"]
        )

        sleep = st.number_input("Sleep Hours", 0, 24, 7)
        previous = st.number_input("Previous Scores", 0, 100, 70)

        motivation = st.selectbox(
            "Motivation Level",
            ["Low", "Medium", "High"]
        )

        internet = st.selectbox("Internet Access", ["Yes", "No"])

        tutoring = st.number_input("Tutoring Sessions", 0, 20, 1)

        teacher = st.selectbox(
            "Teacher Quality",
            ["Low", "Medium", "High"]
        )

        peer = st.selectbox(
            "Peer Influence",
            ["Positive", "Neutral", "Negative"]
        )

        activity = st.number_input("Physical Activity", 0, 10, 3)

        disability = st.selectbox(
            "Learning Disabilities",
            ["Yes", "No"]
        )

        submit = st.form_submit_button("Predict Exam Score")

    if submit:

        student_data = {
            "Hours_Studied": hours,
            "Attendance": attendance,
            "Parental_Involvement": parental,
            "Access_to_Resources": resources,
            "Extracurricular_Activities": extracurricular,
            "Sleep_Hours": sleep,
            "Previous_Scores": previous,
            "Motivation_Level": motivation,
            "Internet_Access": internet,
            "Tutoring_Sessions": tutoring,
            "Teacher_Quality": teacher,
            "Peer_Influence": peer,
            "Physical_Activity": activity,
            "Learning_Disabilities": disability
        }

        try:
            result = predict_exam_score(student_data)

            st.success(f"Predicted Exam Score: {result}")

        except Exception as e:
            st.error(f"Prediction Error: {e}")