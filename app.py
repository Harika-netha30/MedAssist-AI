from streamlit_mic_recorder import speech_to_text

import streamlit as st
import pandas as pd

from symptom_checker import analyze_symptoms
from chatbot import get_response
from report_analyzer import analyze_report

from database import (
    create_database,
    save_assessment,
    get_assessments
)

from users import (
    create_users_table,
    register_user,
    login_user,
    get_all_users,
    get_login_history
)


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="MedAssist AI",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# LOAD CSS
# =====================================================

def load_css():

    try:

        with open(
            "style.css",
            "r",
            encoding="utf-8"
        ) as file:

            css = file.read()


        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )


    except FileNotFoundError:

        st.error(
            "style.css file not found. Please keep style.css in the same folder as app.py."
        )


load_css()


# =====================================================
# DATABASE INITIALIZATION
# =====================================================

create_database()

create_users_table()


# =====================================================
# SESSION STATE
# =====================================================

if "logged_in" not in st.session_state:

    st.session_state.logged_in = False


if "username" not in st.session_state:

    st.session_state.username = ""


if "auth_page" not in st.session_state:

    st.session_state.auth_page = "Login"


if "voice_question" not in st.session_state:

    st.session_state.voice_question = ""


if "voice_response" not in st.session_state:

    st.session_state.voice_response = ""


# =====================================================
# LOGIN / REGISTER PAGE
# =====================================================

if not st.session_state.logged_in:

    st.title(
        "🩺 MedAssist AI"
    )


    st.write(
        "Your AI-powered healthcare assistant"
    )


    st.divider()


    col1, col2 = st.columns(2)


    with col1:

        if st.button(
            "🔐 Login",
            use_container_width=True
        ):

            st.session_state.auth_page = "Login"


    with col2:

        if st.button(
            "📝 Register",
            use_container_width=True
        ):

            st.session_state.auth_page = "Register"


    st.divider()


    # =================================================
    # LOGIN
    # =================================================

    if st.session_state.auth_page == "Login":

        st.subheader(
            "🔐 Login to Your Account"
        )


        st.write(
            "Access your personalized healthcare dashboard."
        )


        username = st.text_input(
            "Username",
            placeholder="Enter your username",
            key="login_username"
        )


        password = st.text_input(
            "Password",
            type="password",
            placeholder="Enter your password",
            key="login_password"
        )


        if st.button(
            "🔐 Login to MedAssist",
            use_container_width=True
        ):


            if (

                not username.strip()

                or not password.strip()

            ):

                st.error(
                    "Please enter username and password."
                )


            else:

                result = login_user(
                    username.strip(),
                    password
                )


                if result:

                    st.session_state.logged_in = True

                    st.session_state.username = (
                        username.strip()
                    )


                    st.success(
                        "Login successful!"
                    )


                    st.rerun()


                else:

                    st.error(
                        "Invalid username or password."
                    )


    # =================================================
    # REGISTER
    # =================================================

    else:

        st.subheader(
            "📝 Create a New Account"
        )


        st.write(
            "Create your MedAssist AI account."
        )


        new_username = st.text_input(
            "Username",
            placeholder="Create a username",
            key="register_username"
        )


        new_password = st.text_input(
            "Password",
            type="password",
            placeholder="Create a password",
            key="register_password"
        )


        confirm_password = st.text_input(
            "Confirm Password",
            type="password",
            placeholder="Confirm your password",
            key="confirm_password"
        )


        if st.button(
            "📝 Create Account",
            use_container_width=True
        ):


            if (

                not new_username.strip()

                or not new_password.strip()

                or not confirm_password.strip()

            ):

                st.error(
                    "Please fill all fields."
                )


            elif new_password != confirm_password:

                st.error(
                    "Passwords do not match."
                )


            else:

                result = register_user(
                    new_username.strip(),
                    new_password
                )


                if result:

                    st.success(
                        "Account created successfully! Please click Login."
                    )


                    st.session_state.auth_page = "Login"


                else:

                    st.error(
                        "Username already exists."
                    )


    st.stop()


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.title(
        "🩺 MedAssist AI"
    )


    st.caption(
        "Healthcare Assistant"
    )


    st.divider()


    st.write(
        "👤 Welcome back"
    )


    st.subheader(
        st.session_state.username
    )


    menu_options = [

        "🏠 Home",

        "🩺 Symptom Checker",

        "💬 AI Chatbot",

        "📄 Medical Report Analyzer",

        "📊 My Assessment History"

    ]


    if st.session_state.username == "HarikaAdmin":

        menu_options.append(
            "👑 Admin Dashboard"
        )


    selected_page = st.radio(
        "Navigation",
        menu_options
    )


    st.divider()


    if st.button(
        "🚪 Logout",
        use_container_width=True
    ):

        st.session_state.logged_in = False

        st.session_state.username = ""

        st.session_state.voice_question = ""

        st.session_state.voice_response = ""


        st.rerun()


# =====================================================
# HOME DASHBOARD
# =====================================================

if selected_page == "🏠 Home":

    st.title(
        "Smarter Healthcare, Better Decisions."
    )


    st.write(
        f"Welcome back, {st.session_state.username}! 👋"
    )


    st.write(
        "MedAssist AI helps you understand symptoms, "
        "analyze medical reports, and receive intelligent "
        "health guidance."
    )


    st.divider()


    # =================================================
    # HOME STATISTICS
    # =================================================

    user_assessments = get_assessments(

        st.session_state.username

    )


    total_assessments = len(

        user_assessments

    )


    if total_assessments > 0:

        latest_assessment = "Available"

    else:

        latest_assessment = "None"


    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.metric(

            "🩺 Total Assessments",

            total_assessments

        )


    with col2:

        st.metric(

            "💬 AI Chatbot",

            "Available"

        )


    with col3:

        st.metric(

            "📄 Report Analyzer",

            "Available"

        )


    with col4:

        st.metric(

            "📋 Latest Assessment",

            latest_assessment

        )


    st.divider()


    st.subheader(

        "🩺 AI-Powered Healthcare Assistance"

    )


    st.write(

        "Your intelligent healthcare companion for accessible "
        "and informative health guidance."

    )


    st.write("")


    col1, col2, col3 = st.columns(3)


    with col1:

        st.subheader(

            "🩺 Symptom Checker"

        )


        st.write(

            "Analyze your symptoms and receive AI-powered "
            "health insights."

        )


    with col2:

        st.subheader(

            "💬 AI Health Chatbot"

        )


        st.write(

            "Ask health-related questions and receive "
            "intelligent responses."

        )


    with col3:

        st.subheader(

            "📄 Report Analyzer"

        )


        st.write(

            "Upload medical reports and receive "
            "AI-assisted analysis."

        )


    st.write("")


    st.info(

        "💡 Use the sidebar to access all MedAssist AI features."

    )


    st.warning(

        "⚠️ MedAssist AI provides informational guidance only "
        "and does not replace professional medical advice."

    )


# =====================================================
# SYMPTOM CHECKER
# =====================================================

elif selected_page == "🩺 Symptom Checker":

    st.title(

        "🩺 AI Symptom Checker"

    )


    st.write(

        "Analyze your symptoms using AI-powered insights."

    )


    st.divider()


    symptom_options = [

        "Fever",

        "Headache",

        "Cough",

        "Cold",

        "Sore throat",

        "Body pain",

        "Fatigue",

        "Nausea",

        "Vomiting",

        "Stomach pain",

        "Diarrhea",

        "Dizziness",

        "Shortness of breath",

        "Chest pain",

        "Other"

    ]


    selected_symptoms = st.multiselect(

        "Select your symptoms",

        symptom_options

    )


    additional_symptoms = st.text_area(

        "Additional symptoms or details",

        height=120,

        placeholder="Describe any additional symptoms..."

    )


    st.write(

        "🎙️ You can also speak your symptoms:"

    )


    voice_input = speech_to_text(

        language="en",

        start_prompt="🎙️ Start Recording",

        stop_prompt="⏹️ Stop Recording",

        just_once=True,

        use_container_width=True,

        key="symptom_voice"

    )


    symptom_parts = []


    if selected_symptoms:

        symptom_parts.extend(

            selected_symptoms

        )


    if additional_symptoms.strip():

        symptom_parts.append(

            additional_symptoms.strip()

        )


    if voice_input:

        symptom_parts.append(

            voice_input

        )


        st.success(

            f"🎙️ Voice input received: {voice_input}"

        )


    symptoms = ", ".join(

        symptom_parts

    )


    if st.button(

        "🔍 Analyze Symptoms",

        use_container_width=True

    ):


        if not symptoms.strip():

            st.warning(

                "Please select, type, or speak at least one symptom."

            )


        else:

            with st.spinner(

                "Analyzing symptoms..."

            ):

                result = analyze_symptoms(

                    symptoms

                )


            st.subheader(

                "📋 AI Analysis Result"

            )


            st.write(

                result

            )


            if isinstance(

                result,

                tuple

            ):

                disease = str(

                    result[0]

                ).strip()


                risk = (

                    str(

                        result[1]

                    ).strip()

                    if len(result) > 1

                    else "Unknown"

                )


            else:

                disease = str(

                    result

                ).strip()


                risk = "Unknown"


            save_assessment(

                st.session_state.username,

                symptoms,

                disease,

                risk

            )


            st.success(

                "Assessment saved successfully!"

            )


# =====================================================
# AI CHATBOT
# =====================================================

elif selected_page == "💬 AI Chatbot":

    st.title(

        "💬 MedAssist AI Chatbot"

    )


    st.write(

        "Ask health-related questions using text or voice."

    )


    st.divider()


    question = st.text_area(

        "Your Question",

        height=120,

        placeholder=(

            "Example: What are the symptoms of dehydration?"

        ),

        key="chat_question"

    )


    st.write(

        "🎙️ Or ask your question using voice:"

    )


    voice_result = speech_to_text(

        language="en",

        start_prompt="🎙️ Start Voice Input",

        stop_prompt="⏹️ Stop Recording",

        just_once=True,

        use_container_width=True,

        key="chat_voice_recorder"

    )


    if voice_result:

        st.session_state.voice_question = voice_result

        st.session_state.voice_response = ""


        st.success(

            "🎙️ Voice message received successfully!"

        )


    if st.session_state.voice_question:

        st.info(

            "📝 Review or edit your voice question before sending it to AI."

        )


        reviewed_voice_question = st.text_area(

            "📝 Review Your Voice Question",

            value=st.session_state.voice_question,

            height=120,

            key="voice_review_box"

        )


        if st.button(

            "📤 Send Voice Question to AI",

            use_container_width=True,

            key="send_voice_to_ai"

        ):


            if not reviewed_voice_question.strip():

                st.warning(

                    "Please enter a question before sending."

                )


            else:

                st.session_state.voice_question = (

                    reviewed_voice_question.strip()

                )


                with st.spinner(

                    "🤖 AI is thinking..."

                ):

                    st.session_state.voice_response = (

                        get_response(

                            st.session_state.voice_question

                        )

                    )


        if st.session_state.voice_response:

            st.subheader(

                "🤖 AI Response"

            )


            st.write(

                st.session_state.voice_response

            )


    if st.button(

        "🤖 Ask AI",

        use_container_width=True,

        key="ask_text_question"

    ):


        if not question.strip():

            st.warning(

                "Please type a question first."

            )


        else:

            with st.spinner(

                "🤖 AI is thinking..."

            ):

                text_response = get_response(

                    question.strip()

                )


            st.subheader(

                "🤖 AI Response"

            )


            st.write(

                text_response

            )


# =====================================================
# MEDICAL REPORT ANALYZER
# =====================================================

elif selected_page == "📄 Medical Report Analyzer":

    st.title(

        "📄 Medical Report Analyzer"

    )


    st.write(

        "Upload your medical report for AI-assisted analysis."

    )


    st.divider()


    uploaded_file = st.file_uploader(

        "Upload your medical report",

        type=[

            "pdf",

            "txt",

            "csv",

            "docx"

        ]

    )


    if uploaded_file is not None:

        if st.button(

            "📊 Analyze Report",

            use_container_width=True

        ):


            with st.spinner(

                "Analyzing report..."

            ):

                result = analyze_report(

                    uploaded_file

                )


            st.subheader(

                "📋 Report Analysis"

            )


            st.write(

                result

            )


# =====================================================
# ASSESSMENT HISTORY
# =====================================================

elif selected_page == "📊 My Assessment History":

    st.title(

        "📊 My Assessment History"

    )


    st.write(

        "View your previous AI health assessments."

    )


    st.divider()


    assessments = get_assessments(

        st.session_state.username

    )


    if assessments:

        # ---------------------------------------------
        # SAFE DATAFRAME CREATION
        # ---------------------------------------------

        df = pd.DataFrame(

            assessments

        )


        # Database returns six values:
        # ID, Username, Symptoms, Disease, Risk Level, Date


        if len(df.columns) == 6:

            df.columns = [

                "ID",

                "Username",

                "Symptoms",

                "Disease",

                "Risk Level",

                "Timestamp"

            ]


        elif len(df.columns) == 5:

            df.columns = [

                "ID",

                "Symptoms",

                "Disease",

                "Risk Level",

                "Timestamp"

            ]


        elif len(df.columns) == 4:

            df.columns = [

                "Symptoms",

                "Disease",

                "Risk Level",

                "Timestamp"

            ]


        else:

            df.columns = [

                f"Column {i + 1}"

                for i in range(

                    len(df.columns)

                )

            ]


        # ---------------------------------------------
        # DATE CONVERSION
        # ---------------------------------------------

        if "Timestamp" in df.columns:

            df["Timestamp"] = pd.to_datetime(

                df["Timestamp"],

                errors="coerce"

            )


        # ---------------------------------------------
        # SUMMARY CARDS
        # ---------------------------------------------

        st.subheader(

            "📌 Assessment Summary"

        )


        total_assessments = len(

            df

        )


        if "Disease" in df.columns:

            assessment_types = df[

                "Disease"

            ].nunique()

        else:

            assessment_types = 0


        if (

            "Timestamp" in df.columns

            and pd.api.types.is_datetime64_any_dtype(

                df["Timestamp"]

            )

        ):

            active_days = (

                df["Timestamp"]

                .dt.date

                .nunique()

            )

        else:

            active_days = 0


        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(

                "🩺 Total Assessments",

                total_assessments

            )


        with col2:

            st.metric(

                "📂 Assessment Types",

                assessment_types

            )


        with col3:

            st.metric(

                "📅 Active Days",

                active_days

            )


        st.divider()


        # ---------------------------------------------
        # DOWNLOAD BUTTON
        # ---------------------------------------------

        download_df = df.copy()


        if "Timestamp" in download_df.columns:

            download_df["Timestamp"] = (

                download_df["Timestamp"]

                .astype(str)

            )


        csv_data = download_df.to_csv(

            index=False

        )


        st.download_button(

            label="📥 Download Assessment History",

            data=csv_data,

            file_name="medassist_assessment_history.csv",

            mime="text/csv",

            use_container_width=True

        )


        st.divider()


        # ---------------------------------------------
        # SYMPTOM FREQUENCY CHART
        # ---------------------------------------------

        st.subheader(

            "📊 Most Frequently Reported Symptoms"

        )


        all_symptoms = []


        if "Symptoms" in df.columns:

            for symptom_text in df["Symptoms"]:

                if pd.notna(symptom_text):

                    symptoms_list = str(

                        symptom_text

                    ).split(",")


                    for symptom in symptoms_list:

                        clean_symptom = (

                            symptom.strip()

                        )


                        if clean_symptom:

                            all_symptoms.append(

                                clean_symptom

                            )


        if all_symptoms:

            symptom_counts = (

                pd.Series(

                    all_symptoms

                )

                .value_counts()

                .head(10)

            )


            st.bar_chart(

                symptom_counts,

                use_container_width=True

            )


        else:

            st.info(

                "No symptom data available for chart."

            )


        st.divider()


        # ---------------------------------------------
        # ASSESSMENT ACTIVITY CHART
        # ---------------------------------------------

        st.subheader(

            "📈 Assessment Activity Over Time"

        )


        if (

            "Timestamp" in df.columns

            and not df["Timestamp"].isna().all()

        ):

            valid_dates = df.dropna(

                subset=[

                    "Timestamp"

                ]

            ).copy()


            daily_activity = (

                valid_dates

                .assign(

                    Date=valid_dates[

                        "Timestamp"

                    ].dt.date

                )

                .groupby(

                    "Date"

                )

                .size()

                .rename(

                    "Assessments"

                )

            )


            st.line_chart(

                daily_activity,

                use_container_width=True

            )


        else:

            st.info(

                "No date data available for chart."

            )


        st.divider()


        # ---------------------------------------------
        # RISK LEVEL CHART
        # ---------------------------------------------

        st.subheader(

            "⚠️ Risk Level Distribution"

        )


        if "Risk Level" in df.columns:

            risk_counts = (

                df["Risk Level"]

                .astype(str)

                .str.strip()

                .value_counts()

            )


            if not risk_counts.empty:

                st.bar_chart(

                    risk_counts,

                    use_container_width=True

                )


            else:

                st.info(

                    "No risk-level data available."

                )


        else:

            st.info(

                "Risk-level data is unavailable."

            )


    else:

        st.info(

            "No assessment history found."

        )


# =====================================================
# ADMIN DASHBOARD
# =====================================================

elif selected_page == "👑 Admin Dashboard":

    if st.session_state.username != "HarikaAdmin":

        st.error(

            "Unauthorized access."

        )


        st.stop()


    st.title(

        "👑 Admin Dashboard"

    )


    st.write(

        "Monitor registered users and login activity."

    )


    st.divider()


    users = get_all_users()


    history = get_login_history()


    total_users = len(

        users

    )


    total_logins = len(

        history

    )


    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(

            "👥 Total Users",

            total_users

        )


    with col2:

        st.metric(

            "🔐 Total Logins",

            total_logins

        )


    with col3:

        st.metric(

            "🟢 Admin Status",

            "Active"

        )


    st.divider()


    # =================================================
    # LOGIN ACTIVITY CHART
    # =================================================

    st.subheader(

        "📈 Login Activity"

    )


    if history:

        history_df = pd.DataFrame(

            history,

            columns=[

                "Username",

                "Login Time"

            ]

        )


        history_df["Login Time"] = pd.to_datetime(

            history_df["Login Time"],

            errors="coerce"

        )


        valid_history = history_df.dropna(

            subset=[

                "Login Time"

            ]

        )


        if not valid_history.empty:

            login_activity = (

                valid_history

                .assign(

                    Date=valid_history[

                        "Login Time"

                    ].dt.date

                )

                .groupby(

                    "Date"

                )

                .size()

                .rename(

                    "Logins"

                )

            )


            st.line_chart(

                login_activity,

                use_container_width=True

            )


        else:

            st.info(

                "No valid login dates available."

            )


    else:

        st.info(

            "No login activity available."

        )


    st.divider()


    # =================================================
    # REGISTERED USERS
    # =================================================

    st.subheader(

        "👥 Registered Users"

    )


    if users:

        users_df = pd.DataFrame(

            users,

            columns=[

                "ID",

                "Username",

                "Login Count"

            ]

        )


        st.dataframe(

            users_df,

            use_container_width=True,

            hide_index=True

        )


    else:

        st.info(

            "No registered users found."

        )


    st.divider()


    # =================================================
    # LOGIN HISTORY
    # =================================================

    st.subheader(

        "🔐 Login History"

    )


    if history:

        history_df = pd.DataFrame(

            history,

            columns=[

                "Username",

                "Login Time"

            ]

        )


        st.dataframe(

            history_df,

            use_container_width=True,

            hide_index=True

        )


    else:

        st.info(

            "No login history found."

        )


# =====================================================
# FOOTER
# =====================================================

st.divider()


st.caption(

    "🩺 MedAssist AI | AI-powered healthcare assistance"

)
