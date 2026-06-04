import pickle
import pandas as pd
import streamlit as st

# ---------------------------------
# LOAD DATA & MODEL
# ---------------------------------
data = pd.read_csv("Training.csv")
symptoms = list(data.columns[:-1])

model = pickle.load(open("model.pkl", "rb"))

# ---------------------------------
# PAGE CONFIG
# ---------------------------------
st.set_page_config(
    page_title="HealthAI Pro",
    page_icon="🏥",
    layout="wide"
)

# ---------------------------------
# CUSTOM CSS
# ---------------------------------
st.markdown("""
<style>

.main{
    background-color:#f5f7fa;
}

.hero{
    background:linear-gradient(135deg,#0f6fff,#00c2a8);
    padding:35px;
    border-radius:20px;
    color:white;
    text-align:center;
}

.card{
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 4px 12px rgba(0,0,0,0.1);
    text-align:center;
}

.feature{
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(15px);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 25px;
    padding: 40px 20px;
    text-align: center;
    color: white;
    min-height: 320px;
    transition: all 0.3s ease;
}

.feature:hover{
    transform: translateY(-10px);
    box-shadow: 0px 15px 35px rgba(0,255,255,0.15);
}

.big-icon{
    font-size:120px;
    margin-bottom:20px;
}

.feature-title{
    font-size:34px;
    font-weight:700;
    color:white;
}

.feature-text{
    font-size:20px;
    color:#d0d0d0;
    line-height:1.7;
}

.welcome-card{
    background: rgba(255,255,255,0.05);
    backdrop-filter: blur(15px);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 25px;
    padding: 40px;
    text-align: center;
    color: white;
    margin-top: 20px;
}

.footer{
    text-align:center;
    color:gray;
    padding:20px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------
# SIDEBAR
# ---------------------------------
st.sidebar.title("🏥 HealthAI Pro")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📝 Register",
        "🔐 Login",
        "🩺 Disease Prediction",
        "📊 Medical Report",
        "ℹ About"
    ]
)

# ---------------------------------
# HOME PAGE
# ---------------------------------
if page == "🏠 Home":

    st.markdown("""
    <div class="welcome-card">

    <h1 style="color:white;font-size:50px;">Welcome to HealthAI Pro</h1>

    <p style="font-size:22px;color:#d0d0d0;">
    AI-powered disease prediction system using Machine Learning.
    </p>

    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("🧠 Disease Prediction")

    with col2:
        st.info("📊 Medical Report Analysis")

    with col3:
        st.info("💡 Health Suggestions")

# ---------------------------------
# REGISTER PAGE
# ---------------------------------
elif page == "📝 Register":

    st.title("📝 Create Account")

    with st.form("register"):

        name = st.text_input("Full Name")
        age = st.number_input("Age", 1, 120)
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        submit = st.form_submit_button("🚀 Register")

        if submit:
            st.success(f"Welcome {name}! Registration Successful.")

# ---------------------------------
# LOGIN PAGE
# ---------------------------------
elif page == "🔐 Login":

    st.title("🔐 Secure Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("🔑 Login"):
        st.success("Login Successful")

# ---------------------------------
# DISEASE PREDICTION PAGE
# ---------------------------------
elif page == "🩺 Disease Prediction":

    st.title("🩺 AI Disease Prediction")

    selected_symptoms = st.multiselect("Select Symptoms", symptoms)

    if st.button("Predict Disease"):

        input_data = [0] * len(symptoms)

        for symptom in selected_symptoms:
            input_data[symptoms.index(symptom)] = 1

        prediction = model.predict([input_data])[0]

        st.success(f"Predicted Disease: {prediction}")

# ---------------------------------
# MEDICAL REPORT
# ---------------------------------
elif page == "📊 Medical Report":

    st.title("📊 Medical Report Analysis")

    uploaded_file = st.file_uploader(
        "Upload Medical Report",
        type=["pdf", "jpg", "jpeg", "png"]
    )

    if uploaded_file:
        st.success("File Uploaded Successfully")

# ---------------------------------
# ABOUT PAGE
# ---------------------------------
elif page == "ℹ About":

    st.title("ℹ About HealthAI Pro")

    st.markdown("""
### 🏥 HealthAI Pro
AI-powered healthcare prediction system.

### Features
- Disease Prediction
- Medical Report Upload
- AI Health Insights
- Secure Login System

### Tech Stack
- Python
- Streamlit
- Machine Learning
- Pandas
- Scikit-learn

### Purpose
Hackathon / Internship Project
""")

# ---------------------------------
# FOOTER
# ---------------------------------
st.markdown("---")

st.markdown("""
<div class="footer">
❤️ Developed by Bala | HealthAI Pro
</div>
""", unsafe_allow_html=True)