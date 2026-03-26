# --- IMPORTS ---
import streamlit as st
import time
import numpy as np

st.set_page_config(page_title="Q-Diabetes AI", layout="wide")

# 📦 SESSION STATE (History)
if "history" not in st.session_state:
    st.session_state.history = []

# 🌌 GLOBAL STYLES
st.markdown("""
<style>
/* ✅ Fix labels visibility */
label {
    color: #374151 !important;
    font-weight: 500 !important;
    font-size: 14px !important;
}

/* Fix number input label specifically */
.stNumberInput label {
    color: #374151 !important;
}

/* Improve input text */
input {
    color: #111827 !important;
}

/* 🌐 Background */
.stApp {
    background-color: #F5F9FF;
    color: #1F2937;
}

/* Layout spacing */
.block-container {
    padding: 2rem 3rem;
}
section[data-testid="stSidebar"] {
    background-color: #111827 !important;
    color: #E5E7EB !important;
}

/* Sidebar text */
section[data-testid="stSidebar"] * {
    color: #E5E7EB !important;
}

/* 🧾 Clean Card */
.glass {
    background: white;
    padding: 28px;
    border-radius: 12px;
    border: 1px solid #E5E7EB;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    margin-bottom: 20px;
}

/* Headings */
h1 {
    color: #1E3A8A;
    font-weight: 600;
}

h2, h3 {
    color: #2563EB;
    font-weight: 500;
}

/* Buttons */
.stButton>button {
    background-color: #2563EB;
    color: white;
    border-radius: 8px;
    height: 3em;
    width: 100%;
    font-weight: 500;
    border: none;
}

.stButton>button:hover {
    background-color: #1E40AF;
}

/* Inputs */
input, .stNumberInput input {
    background-color: #FFFFFF !important;
    color: #111827 !important;
    border-radius: 8px !important;
    border: 1px solid #CBD5E1 !important;
    padding: 10px !important;
}
/* Focus effect (very subtle) */
.stNumberInput input:focus {
    border: 1px solid #2563EB !important;
    box-shadow: 0 0 0 1px #2563EB !important;
}

/* Sidebar */
.css-1d391kg {
    background-color: #FFFFFF !important;
    border-right: 1px solid #E5E7EB;
}

/* Progress bar */
.stProgress > div > div {
    background-color: #2563EB;
}
/* Remove empty white container */
.block-container div:has(> div:empty) {
    display: none !important;
}

/* Alerts */
.stAlert-success {
    background-color: #ECFDF5;
    color: #065F46;
    border-radius: 8px;
}

.stAlert-error {
    background-color: #FEF2F2;
    color: #991B1B;
    border-radius: 8px;
}

.stAlert-warning {
    background-color: #FFFBEB;
    color: #92400E;
    border-radius: 8px;
}
/* ❌ Remove top header */
header {visibility: hidden;}
[data-testid="stToolbar"] {display: none;}
[data-testid="stDecoration"] {display: none;}

/* Sidebar title fix */
section[data-testid="stSidebar"] h2 {
    color: #E5E7EB !important;  /* light gray */
    font-size: 18px !important;
    font-weight: 600 !important;
}

/* Sidebar text */
section[data-testid="stSidebar"] {
    color: #E5E7EB !important;
}
/* Sidebar background */
section[data-testid="stSidebar"] {
    background-color: #111827 !important;
}

/* Radio buttons */
.stRadio label {
    color: #D1D5DB !important;
    font-size: 15px !important;
}

/* Selected item */
.stRadio div[role="radiogroup"] > label[data-baseweb="radio"] > div:first-child {
    border-color: #2563EB !important;
}
/* Sidebar spacing */
section[data-testid="stSidebar"] {
    padding-top: 20px !important;
}

/* Remove extra spacing below sidebar title */
section[data-testid="stSidebar"] > div:first-child {
    margin-bottom: 0 !important;
}

</style>
""", unsafe_allow_html=True)

# 🧭 NAVIGATION
page = st.sidebar.radio("🧭 Navigation", ["Home", "Predict", "Dashboard", "About Model"])

# 🏠 HOME
if page == "Home":
    st.title("⚛️ Quantum Diabetes AI")

    st.markdown("""
    <div class="glass">
    This system combines <b>Machine Learning</b> with <b>Quantum Computing</b> 
    to predict diabetes risk using patient health data.

    <br><br>
    <b>Why it matters?</b><br>
    Early detection can help prevent severe complications and improve quality of life.
    </div>
    """, unsafe_allow_html=True)

# 🩺 PREDICT
elif page == "Predict":
    st.header("🩺 Patient Assessment")

    st.markdown('<div class="glass">', unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        preg = st.number_input("Pregnancies", 0, 20, 1)
        gluc = st.number_input("Glucose", 0, 300, 100)
        bp = st.number_input("Blood Pressure", 0, 200, 70)
        sk = st.number_input("Skin Thickness", 0, 100, 20)

    with c2:
        ins = st.number_input("Insulin", 0, 900, 80)
        bmi = st.number_input("BMI", 0.0, 70.0, 25.0)
        ped = st.number_input("Pedigree Function", 0.0, 3.0, 0.5)
        age = st.number_input("Age", 1, 120, 30)

    if st.button("🚀 Run Quantum Prediction"):

        input_data = np.array([[preg, gluc, bp, sk, ins, bmi, ped, age]])

        with st.spinner("⚛️ Processing Quantum Circuit..."):
            time.sleep(1.5)

        # 🔮 REPLACE WITH YOUR MODEL
        prediction = "Diabetic"
        confidence = 0.84

        # 📝 SAVE HISTORY
        st.session_state.history.append({
            "Pregnancies": preg,
            "Glucose": gluc,
            "BloodPressure": bp,
            "SkinThickness": sk,
            "Insulin": ins,
            "BMI": bmi,
            "Pedigree": ped,
            "Age": age,
            "Prediction": prediction,
            "Confidence": round(confidence * 100, 2)
        })

        st.divider()

        # 🎯 RESULT CARD
        st.markdown('<div class="glass">', unsafe_allow_html=True)

        st.subheader("🧾 Prediction Report")

        if prediction == "Diabetic":
            st.error(f"Prediction: {prediction}")
        else:
            st.success(f"Prediction: {prediction}")

        st.write(f"**Confidence Score:** {confidence*100:.2f}%")
        st.progress(confidence)

        # 📊 Reliability
        if confidence > 0.8:
            st.success("Reliability: High")
        elif confidence > 0.5:
            st.warning("Reliability: Medium")
        else:
            st.error("Reliability: Low")
        
        # 💡 Suggestions
        st.markdown("""
        **Recommended Actions:**
        - Consult a doctor  
        - Monitor blood sugar regularly  
        - Maintain healthy diet & exercise  
        """)

        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# 📊 DASHBOARD
elif page == "Dashboard":
    st.header("📊 Prediction History")

    if len(st.session_state.history) == 0:
        st.info("No predictions yet. Go to Predict page to generate one.")
    else:
        if st.button("🗑️ Clear All History"):
            st.session_state.history = []
            st.rerun()

        for i, record in enumerate(reversed(st.session_state.history)):

            st.markdown('<div class="glass">', unsafe_allow_html=True)

            st.subheader(f"🧾 Report #{len(st.session_state.history)-i}")

            col1, col2 = st.columns(2)

            with col1:
                st.write(f"**Age:** {record['Age']}")
                st.write(f"**Glucose:** {record['Glucose']}")
                st.write(f"**BMI:** {record['BMI']}")
                st.write(f"**Insulin:** {record['Insulin']}")

            with col2:
                st.write(f"**Prediction:** {record['Prediction']}")
                st.write(f"**Confidence:** {record['Confidence']}%")

            st.progress(record["Confidence"] / 100)

            if st.button(f"Delete Report {i}", key=f"del_{i}"):
                st.session_state.history.pop(len(st.session_state.history)-1-i)
                st.rerun()

            st.markdown('</div>', unsafe_allow_html=True)

# ⚛️ ABOUT MODEL
elif page == "About Model":
    st.header("⚛️ Quantum Model")

    st.markdown("""
    <div class="glass">
    This system uses a hybrid Quantum Machine Learning approach:

    - Angle Embedding  
    - Variational Quantum Circuits  
    - Classical optimization (weights & epochs)  

    This helps improve pattern recognition in complex datasets.
    </div>
    """, unsafe_allow_html=True)

# ⚠️ DISCLAIMER
st.sidebar.markdown("---")
st.sidebar.warning(
    "⚠️ This AI system is for educational purposes only and not a substitute for professional medical advice."
)
