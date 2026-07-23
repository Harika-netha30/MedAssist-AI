from streamlit_mic_recorder import speech_to_text
import streamlit as st
import pandas as pd

from modules.symptom_checker import analyze_symptoms
from modules.chatbot import get_response
from modules.report_analyzer import analyze_report
from modules.recommendation import get_recommendation

from database.database import (
    create_database,
    save_assessment,
    get_assessments
)

from database.users import (
    create_users_table,
    register_user,
    login_user
)


# =========================
# PAGE CONFIGURATION
# =========================

st.set_page_config(
    page_title="MedAssist AI",
    page_icon="🏥",
    layout="wide"
)


# =========================
# LOAD CSS
# =========================

def load_css():
    with open("style.css", encoding="utf-8") as file:
        css = file.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )


load_css()


# =========================
# DATABASE INITIALIZATION
# =========================

create_database()
create_users_table()


# =========================
# SESSION STATE
# =========================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""


# =====================================================
# LOGIN / REGISTER
# =====================================================

if not st.session_state.logged_in:

    st.markdown(
        """
        <div class="login-header">
            <h1>🏥 MedAssist AI</h1>
            <p>Your Intelligent Healthcare Assistant</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    option = st.selectbox(
        "Choose an option",
        ["Login", "Register"]
    )


    # =========================
    # LOGIN
    # =========================

    if option == "Login":

        st.subheader("🔐 Login to Your Account")

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("Login"):

            user = login_user(
                username,
                password
            )

            if user is not None:

                st.session_state.logged_in = True
                st.session_state.username = username

                st.success("Login successful!")

                st.rerun()

            else:

                st.error(
                    "Invalid username or password."
                )


    # =========================
    # REGISTER
    # =========================

    else:

        st.subheader("📝 Create Your Account")

        username = st.text_input(
            "Create Username"
        )

        password = st.text_input(
            "Create Password",
            type="password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        if st.button("Register"):

            if (
                username.strip() == ""
                or password.strip() == ""
            ):

                st.warning(
                    "Please fill all fields."
                )

            elif password != confirm_password:

                st.error(
                    "Passwords do not match."
                )

            else:

                result = register_user(
                    username,
                    password
                )

                if result:

                    st.success(
                        "Registration successful. Please login."
                    )

                else:

                    st.error(
                        "Username already exists."
                    )

    st.stop()


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.markdown(
    """
    <div class="sidebar-brand">
        <h1>🏥</h1>
        <h2>MedAssist AI</h2>
    </div>
    """,
    unsafe_allow_html=True
)


st.sidebar.markdown(
    f"""
    <div class="user-card">
        👤 <b>{st.session_state.username}</b>
    </div>
    """,
    unsafe_allow_html=True
)


page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "🩺 Symptom Checker",
        "💬 AI Health Assistant",
        "📄 Medical Report Analyzer",
        "📊 Health Dashboard",
        "ℹ️ About"
    ]
)


if st.sidebar.button("🚪 Logout"):

    st.session_state.logged_in = False
    st.session_state.username = ""

    st.rerun()


# =====================================================
# HOME PAGE
# =====================================================


# =====================================================
# HOME PAGE
# =====================================================

if page == "🏠 Home":

    st.markdown(
        """
        <div class="hero-section">
            <h1>Your Health.<br>Smarter with AI.</h1>
            <p>
                MedAssist AI helps you understand your symptoms,
                analyze basic health reports, and access
                AI-powered healthcare assistance.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )




    st.subheader(
        "What can MedAssist AI help you with?"
    )


    # =========================
    # FEATURE CARDS
    # =========================

    col1, col2, col3 = st.columns(3)


    with col1:

        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon">🩺</div>
                <h3>Symptom Analysis</h3>
                <p>
                    Analyze selected symptoms and receive
                    an AI-generated educational assessment.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )


    with col2:

        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon">🤖</div>
                <h3>AI Health Assistant</h3>
                <p>
                    Ask general health-related questions
                    and get instant educational responses.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )


    with col3:

        st.markdown(
            """
            <div class="feature-card">
                <div class="feature-icon">📄</div>
                <h3>Report Analysis</h3>
                <p>
                    Upload text-based medical reports
                    for basic AI-assisted analysis.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )


    st.markdown("<br>", unsafe_allow_html=True)


    # =========================
    # HEALTH OVERVIEW
    # =========================

    st.subheader("Your Health Overview")


    assessments = get_assessments(
        st.session_state.username
    )


    total_assessments = len(
        assessments
    )


    high_risk = 0
    moderate_risk = 0


    if total_assessments > 0:

        df = pd.DataFrame(
            assessments,
            columns=[
                "ID",
                "Username",
                "Symptoms",
                "Disease",
                "Risk Level",
                "Date"
            ]
        )


        high_risk = len(
            df[
                df["Risk Level"] == "High"
            ]
        )


        moderate_risk = len(
            df[
                df["Risk Level"] == "Moderate"
            ]
        )


    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "🩺 Total Assessments",
            total_assessments
        )


    with col2:

        st.metric(
            "⚠️ Moderate Risk",
            moderate_risk
        )


    with col3:

        st.metric(
            "🚨 High Risk",
            high_risk
        )


    st.markdown("<br>", unsafe_allow_html=True)


    st.subheader("Quick Access")


    col1, col2 = st.columns(2)


    with col1:

        st.info(
            "🩺 Use the Symptom Checker to analyze your symptoms."
        )


    with col2:

        st.info(
            "💬 Ask the AI Health Assistant general health questions."
        )


    st.warning(
        "⚠️ MedAssist AI is an educational project and does not provide medical diagnosis or replace professional healthcare advice."
    )


# =====================================================
# =====================================================
# SYMPTOM CHECKER
# =====================================================

elif page == "🩺 Symptom Checker":

    st.title("🩺 Symptom Checker")

    st.write(
        "Select your symptoms to receive an AI-generated educational health assessment."
    )

    st.info(
        "💡 Select the symptoms you are experiencing. "
        "MedAssist AI will analyze them and provide an educational assessment."
    )

    st.subheader(
        "🔍 What symptoms are you experiencing?"
    )

    symptoms = st.multiselect(
        "Select one or more symptoms:",
        [
            "Fever",
            "Cough",
            "Headache",
            "Fatigue",
            "Body Pain",
            "Sore Throat",
            "Runny Nose",
            "Nausea",
            "Vomiting",
            "Stomach Pain"
        ],
        placeholder="Choose your symptoms..."
    )

    if symptoms:

        st.success(
            f"✅ {len(symptoms)} symptom(s) selected"
        )

    analyze_button = st.button(
        "🔍 Analyze My Symptoms",
        use_container_width=True
    )

    if analyze_button:

        if not symptoms:

            st.warning(
                "Please select at least one symptom before analyzing."
            )

        else:

            disease, risk = analyze_symptoms(symptoms)

            save_assessment(
                st.session_state.username,
                symptoms,
                disease,
                risk
            )

            recommendation = get_recommendation(
                disease,
                risk
            )

            st.success(
                "✅ Symptoms analyzed successfully!"
            )

            st.subheader(
                "🧠 AI Assessment Result"
            )

            col1, col2 = st.columns(2)

            with col1:

                st.info(
                    f"🧠 POSSIBLE CONDITION\n\n{disease}"
                )

            with col2:

                if risk == "High":

                    st.error(
                        f"🚨 RISK LEVEL\n\n{risk}"
                    )

                elif risk == "Moderate":

                    st.warning(
                        f"⚠️ RISK LEVEL\n\n{risk}"
                    )

                else:

                    st.success(
                        f"✅ RISK LEVEL\n\n{risk}"
                    )

            st.subheader(
                "💡 Personalized Recommendation"
            )

            st.info(
                recommendation
            )

            st.subheader(
                "🩺 Selected Symptoms"
            )

            st.write(
                ", ".join(symptoms)
            )

            st.warning(
                "⚠️ This result is for educational purposes only "
                "and is not a medical diagnosis. Please consult "
                "a qualified healthcare professional for medical advice."
            )

# =====================================================


# =====================================================

# =====================================================

# =====================================================
# AI HEALTH ASSISTANT
# =====================================================

elif page == "💬 AI Health Assistant":

    st.title(
        "💬 AI Health Assistant"
    )

    st.write(
        "Ask general health-related questions and receive "
        "educational information from MedAssist AI."
    )


    # =========================
    # CHAT HISTORY
    # =========================

    if "chat_history" not in st.session_state:

        st.session_state.chat_history = []


    # =========================
    # DISPLAY CHAT HISTORY
    # =========================

    for message in st.session_state.chat_history:

        with st.chat_message(
            message["role"]
        ):

            st.write(
                message["content"]
            )


    # =========================
    # MESSAGE INPUT
    # =========================

    user_message = st.text_input(
        "💬 Type your message here:",
        placeholder="Ask a health-related question..."
    )


    if st.button(
        "📤 Send Message"
    ):

        if user_message.strip() == "":

            st.warning(
                "Please enter a message."
            )

        else:

            response = get_response(
                user_message
            )


            st.session_state.chat_history.append(
                {
                    "role": "user",
                    "content": user_message
                }
            )


            st.session_state.chat_history.append(
                {
                    "role": "assistant",
                    "content": response
                }
            )


            st.rerun()
    # =========================
    
    
    # =========================
    # VOICE INPUT
    # =========================

    voice_message = speech_to_text(
        start_prompt="🎙️ Speak",
        stop_prompt="⏹️ Stop",
        language="en",
        use_container_width=True,
        just_once=True
    )


    if voice_message:

        st.session_state.voice_text = voice_message


    # =========================
    # VOICE TEXT REVIEW
    # =========================

    if "voice_text" not in st.session_state:

        st.session_state.voice_text = ""


    reviewed_message = st.text_area(
        "📝 Review your voice message:",
        value=st.session_state.voice_text,
        placeholder="Your spoken message will appear here...",
        height=100
    )


    # =========================
    # SEND VOICE MESSAGE
    # =========================

    if st.button(
        "📤 Send Voice Message"
    ):


        if reviewed_message.strip() == "":

            st.warning(
                "Please speak something first."
            )


        else:


            response = get_response(
                reviewed_message
            )


            st.session_state.chat_history.append(
                {
                    "role": "user",
                    "content": reviewed_message
                }
            )


            st.session_state.chat_history.append(
                {
                    "role": "assistant",
                    "content": response
                }
            )


            st.session_state.voice_text = ""


            st.rerun()



    # =========================
    # CLEAR CHAT
    # =========================

    if st.button(
        "🧹 Clear Chat"
    ):

        st.session_state.chat_history = []

        st.rerun()


    st.divider()


    # =========================
    # MEDICAL DISCLAIMER
    # =========================

    st.warning(
        "⚠️ MedAssist AI provides general educational information "
        "only. It does not provide medical diagnosis or replace "
        "professional healthcare advice."
    )








# =====================================================
# MEDICAL REPORT ANALYZER
# =====================================================

elif page == "📄 Medical Report Analyzer":

    st.title(
        "📄 Medical Report Analyzer"
    )


    st.write(
        "Upload a text-based medical report to receive "
        "a basic AI-assisted educational analysis."
    )


    # =========================
    # INFORMATION BANNER
    # =========================

    st.info(
        "💡 Upload a text-based medical report. "
        "MedAssist AI will analyze the report and highlight "
        "basic findings for educational purposes."
    )


    st.markdown(
        "<br>",
        unsafe_allow_html=True
    )


    # =========================
    # FILE UPLOAD
    # =========================

    st.subheader(
        "📤 Upload Your Medical Report"
    )


    uploaded_file = st.file_uploader(
        "Choose a text-based medical report",
        type=["txt"],
        help="Upload a .txt medical report for analysis."
    )


    if uploaded_file is not None:


        # =========================
        # FILE DETAILS
        # =========================

        st.success(
            f"✅ Report uploaded successfully: "
            f"{uploaded_file.name}"
        )


        report_text = uploaded_file.read().decode(
            "utf-8"
        )


        st.divider()


        # =========================
        # REPORT PREVIEW
        # =========================

        st.subheader(
            "📋 Report Preview"
        )


        st.text_area(
            "Uploaded Report Content",
            report_text,
            height=280
        )


        st.divider()


        # =========================
        # ANALYZE BUTTON
        # =========================

        analyze_report_button = st.button(
            "🔍 Analyze Medical Report",
            use_container_width=True
        )


        if analyze_report_button:


            if report_text.strip() == "":

                st.warning(
                    "⚠️ The uploaded report is empty. "
                    "Please upload a report with content."
                )


            else:


                with st.spinner(
                    "🧠 Analyzing your medical report..."
                ):


                    findings = analyze_report(
                        report_text
                    )


                st.success(
                    "✅ Medical report analysis completed!"
                )


                st.divider()


                # =========================
                # ANALYSIS RESULTS
                # =========================

                st.subheader(
                    "🧠 Analysis Results"
                )


                if findings:


                    for index, finding in enumerate(
                        findings,
                        start=1
                    ):

                        st.info(
                            f"🔹 Finding {index}\n\n"
                            f"{finding}"
                        )


                else:

                    st.success(
                        "✅ No specific findings were identified "
                        "by the basic analysis."
                    )


                st.divider()


                # =========================
                # DISCLAIMER
                # =========================

                st.warning(
                    "⚠️ This analysis is for educational purposes only "
                    "and is not a medical diagnosis. Please consult a "
                    "qualified healthcare professional for interpretation "
                    "of medical reports."
                )

# =====================================================

# =====================================================


# =====================================================
# HEALTH DASHBOARD
# =====================================================

elif page == "📊 Health Dashboard":

    st.title(
        "📊 Health Dashboard"
    )


    assessments = get_assessments(
        st.session_state.username
    )


    if len(assessments) == 0:

        st.info(
            "No health assessments available yet."
        )


    else:

        df = pd.DataFrame(
            assessments,

            columns=[
                "ID",
                "Username",
                "Symptoms",
                "Disease",
                "Risk Level",
                "Date"
            ]
        )


        # =========================
        # KEY METRICS
        # =========================

        total_assessments = len(
            df
        )


        high_risk_count = len(
            df[
                df["Risk Level"] == "High"
            ]
        )


        moderate_risk_count = len(
            df[
                df["Risk Level"] == "Moderate"
            ]
        )


        low_risk_count = len(
            df[
                df["Risk Level"] == "Low"
            ]
        )


        col1, col2, col3, col4 = st.columns(4)


        with col1:

            st.metric(
                "🩺 Total Assessments",
                total_assessments
            )


        with col2:

            st.metric(
                "🚨 High Risk",
                high_risk_count
            )


        with col3:

            st.metric(
                "⚠️ Moderate Risk",
                moderate_risk_count
            )


        with col4:

            st.metric(
                "✅ Low Risk",
                low_risk_count
            )


        st.divider()


        # =========================
        # RISK LEVEL DISTRIBUTION
        # =========================

        st.subheader(
            "📊 Risk Level Distribution"
        )


        risk_counts = df[
            "Risk Level"
        ].value_counts()


        st.bar_chart(
            risk_counts
        )


        # =========================
        # CONDITION DISTRIBUTION
        # =========================

        st.subheader(
            "🩺 Condition Distribution"
        )


        disease_counts = df[
            "Disease"
        ].value_counts()


        st.bar_chart(
            disease_counts
        )


        st.divider()


        # =========================
        # ASSESSMENT HISTORY
        # =========================

        st.subheader(
            "📋 Assessment History"
        )


        display_df = df[
            [
                "Symptoms",
                "Disease",
                "Risk Level",
                "Date"
            ]
        ]


        st.dataframe(
            display_df,

            use_container_width=True,

            hide_index=True
        )


        st.divider()


        # =========================
        # HEALTH INSIGHT
        # =========================

        st.subheader(
            "💡 Health Insight"
        )


        if high_risk_count > 0:

            st.error(
                "🚨 You have high-risk assessments in your history. "
                "Please consult a qualified healthcare professional."
            )


        elif moderate_risk_count > 0:

            st.warning(
                "⚠️ Some assessments indicate moderate risk. "
                "Monitor your symptoms and seek professional advice "
                "if symptoms persist."
            )


        else:

            st.success(
                "✅ Your recorded assessments currently show low-risk results."
            )


# =====================================================
# ABOUT
# =====================================================

elif page == "ℹ️ About":

    st.title(
        "ℹ️ About MedAssist AI"
    )


    st.write(
        "MedAssist AI is a healthcare support application built "
        "using Python, Machine Learning, SQLite, and Streamlit."
    )


    st.subheader(
        "Technologies Used"
    )


    st.write(
        "🐍 Python"
    )


    st.write(
        "🤖 Machine Learning"
    )


    st.write(
        "🌲 Random Forest Classifier"
    )


    st.write(
        "📊 Pandas"
    )


    st.write(
        "🗄️ SQLite"
    )


    st.write(
        "💬 AI Chatbot"
    )


    st.write(
        "📄 Medical Report Analyzer"
    )


    st.write(
        "🔐 User Authentication"
    )


    st.write(
        "💡 Recommendation System"
    )


    st.write(
        "🎨 Custom CSS"
    )


    st.write(
        "🖥️ Streamlit"
    )


    st.subheader(
        "Disclaimer"
    )


    st.warning(
        "This application is developed for educational purposes only. "
        "The predictions should not be considered medical advice "
        "or professional diagnosis."
    )

