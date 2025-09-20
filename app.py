import streamlit as st
import pandas as pd
import joblib
import time

# Apply world-class premium styling
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@100;300;400;500;600;700;800;900&display=swap');
    
    * {
        font-family: 'Outfit', sans-serif;
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    .main {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        padding: 2rem;
        min-height: 100vh;
    }
    
    .header-container {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 3rem;
        border-radius: 24px;
        text-align: center;
        margin-bottom: 2.5rem;
        box-shadow: 0 25px 50px rgba(0, 0, 0, 0.25);
        color: white;
        animation: fadeIn 1.2s ease-out;
        position: relative;
        overflow: hidden;
    }
    
    .header-container::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(86,119,252,0.2) 0%, transparent 70%);
        animation: rotate 20s linear infinite;
        pointer-events: none;
    }
    
    @keyframes rotate {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(-30px) scale(0.95); }
        to { opacity: 1; transform: translateY(0) scale(1); }
    }
    
    .header-title {
        font-size: 3.2rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
        background: linear-gradient(135deg, #00c6ff 0%, #0072ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        position: relative;
    }
    
    .header-subtitle {
        font-size: 1.3rem;
        font-weight: 400;
        opacity: 0.85;
        max-width: 600px;
        margin: 0 auto;
        line-height: 1.6;
    }
    
    .input-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 24px;
        padding: 3rem;
        box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3);
        margin-bottom: 2.5rem;
        animation: slideUp 1s ease;
        position: relative;
        overflow: hidden;
    }
    
    .input-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(0, 198, 255, 0.5), transparent);
    }
    
    @keyframes slideUp {
        from { opacity: 0; transform: translateY(40px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .section-title {
        color: #00c6ff;
        font-weight: 600;
        margin-bottom: 2rem;
        font-size: 1.5rem;
        padding-left: 16px;
        border-left: 4px solid #0072ff;
        text-shadow: 0 0 15px rgba(0, 198, 255, 0.3);
    }
    
    .stButton>button {
        background: linear-gradient(135deg, #00c6ff 0%, #0072ff 100%);
        color: white;
        border: none;
        border-radius: 50px;
        padding: 1.1rem 3rem;
        font-weight: 600;
        font-size: 1.2rem;
        width: 100%;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        box-shadow: 0 10px 30px rgba(0, 114, 255, 0.4);
        margin-top: 2rem;
        position: relative;
        overflow: hidden;
        letter-spacing: 0.5px;
    }
    
    .stButton>button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent);
        transition: 0.5s;
    }
    
    .stButton>button:hover::before {
        left: 100%;
    }
    
    .stButton>button:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 0 15px 35px rgba(0, 114, 255, 0.6);
    }
    
    .risk-high {
        background: linear-gradient(135deg, #ff416c 0%, #ff4b2b 100%);
        color: white;
        padding: 3rem;
        border-radius: 24px;
        text-align: center;
        box-shadow: 0 20px 40px rgba(255, 75, 43, 0.3);
        margin-top: 2.5rem;
        animation: pulse 2s infinite ease-in-out;
        position: relative;
        overflow: hidden;
    }
    
    .risk-high::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255, 255, 255, 0.1) 0%, transparent 70%);
        animation: rotate 15s linear infinite;
        pointer-events: none;
    }
    
    .risk-low {
        background: linear-gradient(135deg, #00b09b 0%, #96c93d 100%);
        color: white;
        padding: 3rem;
        border-radius: 24px;
        text-align: center;
        box-shadow: 0 20px 40px rgba(150, 201, 61, 0.3);
        margin-top: 2.5rem;
        animation: pulse 2s infinite ease-in-out;
        position: relative;
        overflow: hidden;
    }
    
    .risk-low::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255, 255, 255, 0.1) 0%, transparent 70%);
        animation: rotate 15s linear infinite;
        pointer-events: none;
    }
    
    @keyframes pulse {
        0% { transform: scale(1); box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3); }
        50% { transform: scale(1.02); box-shadow: 0 25px 45px rgba(0, 0, 0, 0.4); }
        100% { transform: scale(1); box-shadow: 0 20px 40px rgba(0, 0, 0, 0.3); }
    }
    
    .stNumberInput input, .stSelectbox select, .stSlider input {
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 1rem;
        background: rgba(0, 0, 0, 0.2);
        color: white;
        font-weight: 400;
    }
    
    .stSlider div {
        color: white;
    }
    
    .footer {
        text-align: center;
        margin-top: 4rem;
        color: rgba(255, 255, 255, 0.6);
        font-size: 0.95rem;
        padding: 2rem;
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    .input-group {
        display: flex;
        flex-wrap: wrap;
        gap: 2rem;
        margin-bottom: 2rem;
    }
    
    .input-column {
        flex: 1;
        min-width: 280px;
    }
    
    .pulse-icon {
        font-size: 3rem;
        margin-bottom: 1.5rem;
        display: block;
        text-align: center;
        animation: heartbeat 1.8s infinite;
        text-shadow: 0 0 20px rgba(0, 198, 255, 0.7);
    }
    
    @keyframes heartbeat {
        0% { transform: scale(1); }
        5% { transform: scale(1.2); }
        10% { transform: scale(1); }
        15% { transform: scale(1.2); }
        20% { transform: scale(1); }
        100% { transform: scale(1); }
    }
    
    .glow-text {
        text-shadow: 0 0 15px rgba(0, 198, 255, 0.5);
    }
    
    /* Custom label styling */
    .stSlider label, .stSelectbox label, .stNumberInput label {
        color: rgba(255, 255, 255, 0.85) !important;
        font-weight: 500 !important;
        font-size: 1.05rem !important;
        margin-bottom: 0.5rem !important;
    }
    
    /* Custom select dropdown styling */
    .stSelectbox div[data-baseweb="select"] {
        background: rgba(0, 0, 0, 0.2) !important;
        border-radius: 16px !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

# Load saved model, scaler, and expected columns
model = joblib.load("LG_heart.pkl")  # Logistic Regression model
scaler = joblib.load("scaler.pkl")
expected_columns = joblib.load("columns.pkl")

# Header section
st.markdown("""
<div class="header-container">
    <div class="pulse-icon">❤️</div>
    <div class="header-title">CardioScan AI</div>
    <div class="header-subtitle">Advanced heart disease risk assessment powered by predictive analytics</div>
</div>
""", unsafe_allow_html=True)

# Create input card
st.markdown('<div class="input-card">', unsafe_allow_html=True)

# Create two columns for better layout
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="section-title">Personal Information</div>', unsafe_allow_html=True)
    age = st.slider("Age", 18, 100, 40)
    sex = st.selectbox("Sex", ["M", "F"])
    chest_pain = st.selectbox("Chest Pain Type", ["ATA", "NAP", "TA", "ASY"])
    resting_bp = st.number_input("Resting Blood Pressure (mm Hg)", 80, 200, 120)
    cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 600, 200)

with col2:
    st.markdown('<div class="section-title">Medical Details</div>', unsafe_allow_html=True)
    fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dL", [0, 1])
    resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
    max_hr = st.slider("Max Heart Rate", 60, 220, 150)
    exercise_angina = st.selectbox("Exercise-Induced Angina", ["Y", "N"])
    oldpeak = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0)
    st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])

st.markdown('</div>', unsafe_allow_html=True)

# When Predict is clicked
if st.button("Analyze Heart Health"):
    with st.spinner("🧠 Analyzing biomarkers with AI..."):
        time.sleep(2)  # Simulate processing time
        
        # Create a raw input dictionary
        raw_input = {
            'Age': age,
            'RestingBP': resting_bp,
            'Cholesterol': cholesterol,
            'FastingBS': fasting_bs,
            'MaxHR': max_hr,
            'Oldpeak': oldpeak,
            'Sex_' + sex: 1,
            'ChestPainType_' + chest_pain: 1,
            'RestingECG_' + resting_ecg: 1,
            'ExerciseAngina_' + exercise_angina: 1,
            'ST_Slope_' + st_slope: 1
        }

        # Create input dataframe
        input_df = pd.DataFrame([raw_input])

        # Fill in missing columns with 0s
        for col in expected_columns:
            if col not in input_df.columns:
                input_df[col] = 0

        # Reorder columns
        input_df = input_df[expected_columns]

        # Scale the input
        scaled_input = scaler.transform(input_df)

        # Make prediction (Logistic Regression)
        prediction = model.predict(scaled_input)[0]
        probability = model.predict_proba(scaled_input)[0][1]  # Probability of heart disease

        # Show result with premium styling
        if prediction == 1:
            st.markdown(f"""
            <div class="risk-high">
                <h2>⚠️ Elevated Cardiovascular Risk Detected</h2>
                <p style="font-size: 1.5rem; margin: 2rem 0;">Based on advanced analysis, your heart disease risk probability is: <strong>{probability:.1%}</strong></p>
                <p>We recommend consulting with a cardiologist for a comprehensive evaluation.</p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="risk-low">
                <h2>✅ Optimal Cardiovascular Health</h2>
                <p style="font-size: 1.5rem; margin: 2rem 0;">Based on advanced analysis, your heart disease risk probability is: <strong>{probability:.1%}</strong></p>
                <p>Continue maintaining heart-healthy habits with regular check-ups.</p>
            </div>
            """, unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    <p><strong>Medical Disclaimer:</strong> This AI-powered assessment provides preliminary insights only and should not replace professional medical advice, diagnosis, or treatment.</p>
    <p>Created with ❤️</p>
</div>
""", unsafe_allow_html=True)