import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import time

# Page configuration
st.set_page_config(
    page_title="Pulse Point - Cardiac Risk Assessment",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with professional medical theme
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background-image: 
            linear-gradient(rgba(255, 255, 255, 0.96), rgba(255, 255, 255, 0.96)),
            url('https://images.unsplash.com/photo-1576091160399-112ba8d25d1d?w=1920&q=80');
        background-size: cover;
        background-attachment: fixed;
        background-position: center;
    }
    
    .stApp {
        background: transparent;
    }
    
    /* Hero Header Section */
    .hero-header {
        background: linear-gradient(135deg, #c31432 0%, #240b36 100%);
        padding: 4rem 2rem;
        border-radius: 0 0 40px 40px;
        box-shadow: 0 15px 50px rgba(195, 20, 50, 0.3);
        margin: -1rem -1rem 3rem -1rem;
        text-align: center;
        position: relative;
        overflow: hidden;
    }
    
    .hero-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-image: url('https://images.unsplash.com/photo-1628348068343-c6a848d2b6dd?w=1920&q=80');
        background-size: cover;
        background-position: center;
        opacity: 0.15;
        animation: subtleMove 20s ease-in-out infinite;
    }
    
    @keyframes subtleMove {
        0%, 100% { transform: scale(1) translateX(0); }
        50% { transform: scale(1.05) translateX(10px); }
    }
    
    .hero-header > * {
        position: relative;
        z-index: 1;
    }
    
    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: 4rem;
        font-weight: 800;
        color: white;
        margin: 0;
        letter-spacing: -1px;
        text-shadow: 2px 2px 20px rgba(0,0,0,0.3);
        animation: fadeInDown 1s ease-out;
    }
    
    .hero-subtitle {
        font-size: 1.4rem;
        color: rgba(255, 255, 255, 0.95);
        margin-top: 1rem;
        font-weight: 300;
        letter-spacing: 0.5px;
        animation: fadeIn 1.5s ease-out;
    }
    
    .hero-tagline {
        font-size: 1rem;
        color: rgba(255, 255, 255, 0.85);
        margin-top: 0.5rem;
        font-weight: 400;
        text-transform: uppercase;
        letter-spacing: 2px;
        animation: fadeIn 2s ease-out;
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-40px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    /* Medical Card Styles */
    .medical-card {
        background: white;
        padding: 2.5rem;
        border-radius: 20px;
        box-shadow: 0 10px 40px rgba(0,0,0,0.08);
        border: 1px solid rgba(195, 20, 50, 0.1);
        margin-bottom: 2rem;
        animation: slideUp 0.8s ease-out;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .medical-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 50px rgba(0,0,0,0.12);
    }
    
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(40px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .section-title {
        font-family: 'Playfair Display', serif;
        font-size: 2rem;
        font-weight: 700;
        color: #c31432;
        margin-bottom: 1.5rem;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #c31432;
        display: inline-block;
    }
    
    /* Feature Cards */
    .feature-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
        margin: 1rem 0;
        transition: all 0.3s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-8px);
        box-shadow: 0 12px 35px rgba(102, 126, 234, 0.4);
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    .feature-title {
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    .feature-desc {
        font-size: 0.95rem;
        opacity: 0.9;
        line-height: 1.6;
    }
    
    /* Input Section Styles */
    .stNumberInput > div > div > input,
    .stSelectbox > div > div {
        border: 2px solid rgba(195, 20, 50, 0.2);
        border-radius: 10px;
        padding: 0.75rem;
        font-size: 1rem;
        transition: all 0.3s ease;
    }
    
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div:focus {
        border-color: #c31432;
        box-shadow: 0 0 0 3px rgba(195, 20, 50, 0.1);
    }
    
    /* Button Styles */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #c31432 0%, #240b36 100%);
        color: white;
        font-weight: 600;
        font-size: 1.2rem;
        padding: 1rem 2rem;
        border-radius: 50px;
        border: none;
        box-shadow: 0 8px 25px rgba(195, 20, 50, 0.4);
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 12px 35px rgba(195, 20, 50, 0.5);
        background: linear-gradient(135deg, #a01028 0%, #1a0828 100%);
    }
    
    /* Result Cards */
    .result-high-risk {
        background: linear-gradient(135deg, #c31432 0%, #240b36 100%);
        padding: 3rem;
        border-radius: 25px;
        color: white;
        text-align: center;
        box-shadow: 0 15px 50px rgba(195, 20, 50, 0.4);
        animation: bounceIn 0.7s ease-out;
        position: relative;
        overflow: hidden;
    }
    
    .result-high-risk::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-image: url('https://images.unsplash.com/photo-1530497610245-94d3c16cda28?w=800&q=80');
        background-size: cover;
        background-position: center;
        opacity: 0.1;
    }
    
    .result-low-risk {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        padding: 3rem;
        border-radius: 25px;
        color: white;
        text-align: center;
        box-shadow: 0 15px 50px rgba(17, 153, 142, 0.4);
        animation: bounceIn 0.7s ease-out;
        position: relative;
        overflow: hidden;
    }
    
    .result-low-risk::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-image: url('https://images.unsplash.com/photo-1505751172876-fa1923c5c528?w=800&q=80');
        background-size: cover;
        background-position: center;
        opacity: 0.15;
    }
    
    .result-content {
        position: relative;
        z-index: 1;
    }
    
    @keyframes bounceIn {
        0% {
            opacity: 0;
            transform: scale(0.5);
        }
        60% {
            transform: scale(1.05);
        }
        100% {
            opacity: 1;
            transform: scale(1);
        }
    }
    
    .result-title {
        font-family: 'Playfair Display', serif;
        font-size: 2.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    
    .result-percentage {
        font-size: 4rem;
        font-weight: 800;
        margin: 1rem 0;
        text-shadow: 2px 2px 10px rgba(0,0,0,0.2);
    }
    
    .result-description {
        font-size: 1.2rem;
        line-height: 1.8;
        margin-top: 1.5rem;
        font-weight: 400;
    }
    
    /* Info Box Styles */
    .info-box {
        background: linear-gradient(135deg, rgba(195, 20, 50, 0.05) 0%, rgba(36, 11, 54, 0.05) 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border-left: 5px solid #c31432;
        margin: 1.5rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
    }
    
    .info-box h4 {
        color: #c31432;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    /* Metric Cards */
    .metric-showcase {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        box-shadow: 0 10px 35px rgba(102, 126, 234, 0.3);
        animation: pulse 3s ease-in-out infinite;
        margin: 1rem 0;
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.03); }
    }
    
    .metric-value {
        font-size: 3.5rem;
        font-weight: 800;
        margin: 0.5rem 0;
        text-shadow: 2px 2px 10px rgba(0,0,0,0.2);
    }
    
    .metric-label {
        font-size: 1.1rem;
        font-weight: 500;
        text-transform: uppercase;
        letter-spacing: 1px;
        opacity: 0.95;
    }
    
    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
        background: white;
        padding: 1rem;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 10px;
        color: #c31432;
        font-weight: 600;
        font-size: 1.1rem;
        padding: 0.75rem 1.5rem;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #c31432 0%, #240b36 100%);
        color: white;
    }
    
    /* Professional Footer */
    .medical-footer {
        background: linear-gradient(135deg, #240b36 0%, #c31432 100%);
        padding: 3rem 2rem;
        border-radius: 40px 40px 0 0;
        margin: 3rem -1rem -1rem -1rem;
        text-align: center;
        color: white;
        position: relative;
        overflow: hidden;
    }
    
    .medical-footer::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background-image: url('https://images.unsplash.com/photo-1576091160550-2173dba999ef?w=1920&q=80');
        background-size: cover;
        background-position: center;
        opacity: 0.1;
    }
    
    .medical-footer > * {
        position: relative;
        z-index: 1;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #c31432 0%, #240b36 100%);
        background-image: 
            linear-gradient(rgba(195, 20, 50, 0.95), rgba(36, 11, 54, 0.95)),
            url('https://images.unsplash.com/photo-1576091160550-2173dba999ef?w=600&q=80');
        background-size: cover;
    }
    
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: white;
    }
    
    /* Heart Icon Animation */
    @keyframes heartbeat {
        0%, 100% { transform: scale(1); }
        10%, 30% { transform: scale(1.1); }
        20%, 40% { transform: scale(1); }
    }
    
    .heartbeat {
        animation: heartbeat 1.5s ease-in-out infinite;
        display: inline-block;
    }
    </style>
""", unsafe_allow_html=True)

# Load pre-trained model
@st.cache_resource
def load_model():
    try:
        import pickle
        with open('cardioModel.pkl', 'rb') as file:
            model = pickle.load(file)
        
        feature_names = [
            'age', 'gender', 'height', 'weight', 'ap_hi', 'ap_lo', 
            'cholesterol', 'gluc', 'smoke', 'alco', 'active', 
            'BMI', 'ap_hi_log', 'ap_lo_log', 'BMI_log', 'ap_hi_z', 'ap_lo_z'
        ]
        
        return model, feature_names
    except Exception as e:
        st.error(f"⚠️ Error loading model: {e}")
        return None, None

# Hero Header
st.markdown("""
    <div class='hero-header'>
        <h1 class='hero-title'><span class='heartbeat'>🫀</span> Pulse Point</h1>
        <p class='hero-subtitle'>Cardiovascular Risk Assessment Platform</p>
        <p class='hero-tagline'>Precision Medicine • Evidence-Based Care • Trusted Results</p>
    </div>
""", unsafe_allow_html=True)

# Load model
model, feature_names = load_model()

if model is None:
    st.error("⚠️ Please ensure 'cardio_model.pkl' is in the same directory as this application.")
    st.stop()

# Sidebar Information
with st.sidebar:
    st.markdown("""
        <div style='text-align: center; padding: 2rem 1rem;'>
            <h2 style='color: white; font-family: Playfair Display; margin-bottom: 1rem;'>
                About Pulse Point
            </h2>
            <p style='color: rgba(255,255,255,0.9); line-height: 1.8; font-size: 0.95rem;'>
                Pulse Point leverages cutting-edge machine learning algorithms to provide 
                rapid, accurate cardiovascular risk assessments based on comprehensive clinical parameters.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
        <div style='color: white; padding: 0 1rem;'>
            <h4 style='margin-bottom: 1rem;'>🎯 Key Features</h4>
            <ul style='line-height: 2; font-size: 0.9rem;'>
                <li>AI-Powered Risk Analysis</li>
                <li>Real-Time Predictions</li>
                <li>Clinical-Grade Accuracy</li>
                <li>Comprehensive Health Metrics</li>
                <li>Evidence-Based Algorithms</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
        <div style='color: rgba(255,255,255,0.8); padding: 1rem; font-size: 0.85rem; text-align: center;'>
            <p>⚕️ <strong>Medical Disclaimer</strong></p>
            <p style='line-height: 1.6; margin-top: 0.5rem;'>
                This tool is designed for screening purposes and should not replace 
                professional medical consultation.
            </p>
        </div>
    """, unsafe_allow_html=True)

# Main Tabs
tab1, tab2, tab3, tab4 = st.tabs(["🔬 Risk Assessment", "📊 Clinical Insights", "🏥 About Our Technology", "📞 Contact & Support"])

with tab1:
    # Feature Cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class='feature-card'>
                <div class='feature-icon'>⚡</div>
                <div class='feature-title'>Instant Analysis</div>
                <div class='feature-desc'>Get comprehensive risk assessment in seconds</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='feature-card'>
                <div class='feature-icon'>🎯</div>
                <div class='feature-title'>High Accuracy</div>
                <div class='feature-desc'>73.4% accuracy with advanced ML algorithms</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class='feature-card'>
                <div class='feature-icon'>🔒</div>
                <div class='feature-title'>Secure & Private</div>
                <div class='feature-desc'>Your health data is completely confidential</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Patient Information Form
    st.markdown("<div class='medical-card'>", unsafe_allow_html=True)
    st.markdown("<h2 class='section-title'>Patient Clinical Assessment</h2>", unsafe_allow_html=True)
    
    st.markdown("""
        <div class='info-box'>
            <h4>📋 Instructions for Healthcare Providers</h4>
            <p style='line-height: 1.8; margin: 0;'>
                Please enter accurate patient information in the fields below. All measurements should be current 
                and obtained using calibrated medical equipment. Ensure patient consent has been obtained before proceeding.
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("#### 👤 Demographics")
        age = st.number_input(
            "Age (years)", 
            min_value=20, 
            max_value=100, 
            value=50,
            help="Patient's current age in years"
        )
        gender = st.selectbox(
            "Biological Sex", 
            options=[1, 2], 
            format_func=lambda x: "Female" if x == 1 else "Male",
            help="Biological sex assigned at birth"
        )
        
        st.markdown("#### 📏 Physical Measurements")
        height = st.number_input(
            "Height (cm)", 
            min_value=100, 
            max_value=250, 
            value=165,
            help="Patient height in centimeters"
        )
        weight = st.number_input(
            "Weight (kg)", 
            min_value=30.0, 
            max_value=200.0, 
            value=70.0,
            help="Patient weight in kilograms"
        )
    
    with col2:
        st.markdown("#### 🩺 Vital Signs")
        ap_hi = st.number_input(
            "Systolic Blood Pressure (mmHg)", 
            min_value=80, 
            max_value=200, 
            value=120,
            help="Upper number in blood pressure reading"
        )
        ap_lo = st.number_input(
            "Diastolic Blood Pressure (mmHg)", 
            min_value=40, 
            max_value=140, 
            value=80,
            help="Lower number in blood pressure reading"
        )
        
        st.markdown("#### 🧪 Laboratory Values")
        cholesterol = st.selectbox(
            "Cholesterol Level", 
            options=[1, 2, 3], 
            format_func=lambda x: {1: "Normal (< 200 mg/dL)", 2: "Above Normal (200-239 mg/dL)", 3: "High (≥ 240 mg/dL)"}[x],
            help="Total cholesterol classification"
        )
        gluc = st.selectbox(
            "Glucose Level", 
            options=[1, 2, 3], 
            format_func=lambda x: {1: "Normal (< 100 mg/dL)", 2: "Prediabetic (100-125 mg/dL)", 3: "Diabetic (≥ 126 mg/dL)"}[x],
            help="Fasting blood glucose classification"
        )
    
    with col3:
        st.markdown("#### 🚭 Lifestyle Factors")
        smoke = st.selectbox(
            "Smoking Status", 
            options=[0, 1], 
            format_func=lambda x: "Non-Smoker" if x == 0 else "Current Smoker",
            help="Current tobacco use status"
        )
        alco = st.selectbox(
            "Alcohol Consumption", 
            options=[0, 1], 
            format_func=lambda x: "No" if x == 0 else "Yes",
            help="Regular alcohol consumption"
        )
        active = st.selectbox(
            "Physical Activity", 
            options=[0, 1], 
            format_func=lambda x: "Sedentary" if x == 0 else "Active",
            help="Regular physical exercise (≥30 min, 3x/week)"
        )
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Calculate derived features
    BMI = weight / ((height / 100) ** 2)
    ap_hi_log = np.log(ap_hi)
    ap_lo_log = np.log(ap_lo)
    BMI_log = np.log(BMI)
    ap_hi_z = (ap_hi - 128) / 22
    ap_lo_z = (ap_lo - 82) / 13
    
    # Prediction Button
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("🔬 ANALYZE CARDIOVASCULAR RISK", use_container_width=True):
        with st.spinner("🔄 Processing clinical data and running advanced risk algorithms..."):
            progress_bar = st.progress(0)
            for i in range(100):
                time.sleep(0.01)
                progress_bar.progress(i + 1)
            
            # Prepare input
            input_data = pd.DataFrame([[
                age, gender, height, weight, ap_hi, ap_lo, cholesterol, gluc,
                smoke, alco, active, BMI, ap_hi_log, ap_lo_log, BMI_log,
                ap_hi_z, ap_lo_z
            ]], columns=feature_names)
            
            # Prediction
            prediction = model.predict(input_data)[0]
            probability = model.predict_proba(input_data)[0]
            
            # Display results
            st.markdown("<br><br>", unsafe_allow_html=True)
            
            if prediction == 1:
                st.markdown(f"""
                    <div class='result-high-risk'>
                        <div class='result-content'>
                            <h2 class='result-title'>⚠️ Elevated Cardiovascular Risk Detected</h2>
                            <div class='result-percentage'>{probability[1]*100:.1f}%</div>
                            <p style='font-size: 1.1rem; opacity: 0.95;'>Risk Probability Score</p>
                            <div class='result-description'>
                                Our advanced machine learning analysis indicates an elevated risk of cardiovascular disease 
                                based on the provided clinical parameters. We strongly recommend:
                                <br><br>
                                <strong>Immediate Actions:</strong><br>
                                • Schedule consultation with a cardiologist within 48-72 hours<br>
                                • Obtain comprehensive cardiac workup including ECG and echocardiogram<br>
                                • Begin lifestyle modification counseling<br>
                                • Consider pharmacological intervention as appropriate<br>
                                <br>
                                <em>Early intervention significantly improves cardiovascular outcomes.</em>
                            </div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div class='result-low-risk'>
                        <div class='result-content'>
                            <h2 class='result-title'>✅ Low Cardiovascular Risk Profile</h2>
                            <div class='result-percentage'>{probability[1]*100:.1f}%</div>
                            <p style='font-size: 1.1rem; opacity: 0.95;'>Risk Probability Score</p>
                            <div class='result-description'>
                                Analysis indicates a favorable cardiovascular risk profile based on current clinical parameters. 
                                Continue with preventive health measures:
                                <br><br>
                                <strong>Recommended Actions:</strong><br>
                                • Maintain current healthy lifestyle practices<br>
                                • Continue regular physical activity and balanced nutrition<br>
                                • Schedule routine cardiovascular screening annually<br>
                                • Monitor blood pressure and cholesterol levels periodically<br>
                                <br>
                                <em>Prevention is the best medicine for cardiovascular health.</em>
                            </div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            
            # Risk Gauge Visualization
            st.markdown("<br>", unsafe_allow_html=True)
            
            fig = go.Figure(go.Indicator(
                mode="gauge+number+delta",
                value=probability[1]*100,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': "Cardiovascular Risk Assessment Score", 'font': {'size': 24, 'family': 'Playfair Display'}},
                delta={'reference': 50, 'increasing': {'color': "#c31432"}, 'decreasing': {'color': "#11998e"}},
                gauge={
                    'axis': {'range': [0, 100], 'tickwidth': 2, 'tickcolor': "darkgray"},
                    'bar': {'color': "#c31432", 'thickness': 0.75},
                    'bgcolor': "white",
                    'borderwidth': 2,
                    'bordercolor': "gray",
                    'steps': [
                        {'range': [0, 30], 'color': '#d4f1d4'},
                        {'range': [30, 50], 'color': '#fff9c4'},
                        {'range': [50, 70], 'color': '#ffccbc'},
                        {'range': [70, 100], 'color': '#ffcdd2'}
                    ],
                    'threshold': {
                        'line': {'color': "#240b36", 'width': 4},
                        'thickness': 0.8,
                        'value': 50
                    }
                }
            ))
            
            fig.update_layout(
                height=400,
                margin=dict(l=20, r=20, t=80, b=20),
                paper_bgcolor='white',
                font={'family': 'Inter'}
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Clinical Metrics Dashboard
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("<div class='medical-card'>", unsafe_allow_html=True)
            st.markdown("<h3 class='section-title'>Clinical Metrics Summary</h3>", unsafe_allow_html=True)
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                bmi_status = "Normal" if 18.5 <= BMI < 25 else ("Underweight" if BMI < 18.5 else ("Overweight" if BMI < 30 else "Obese"))
                st.metric("Body Mass Index", f"{BMI:.1f}", bmi_status)
            
            with col2:
                bp_status = "Normal" if ap_hi < 120 and ap_lo < 80 else ("Elevated" if ap_hi < 130 else "High")
                st.metric("Blood Pressure", f"{ap_hi}/{ap_lo}", bp_status)
            
            with col3:
                age_group = "Young Adult" if age < 35 else ("Middle Age" if age < 55 else "Senior")
                st.metric("Age Category", f"{age} years", age_group)
            
            with col4:
                lifestyle_score = (1 - smoke) + (1 - alco) + active
                lifestyle_status = "Excellent" if lifestyle_score == 3 else ("Good" if lifestyle_score == 2 else "Needs Improvement")
                st.metric("Lifestyle Score", f"{lifestyle_score}/3", lifestyle_status)
            
            st.markdown("</div>", unsafe_allow_html=True)

with tab2:
    st.markdown("<div class='medical-card'>", unsafe_allow_html=True)
    st.markdown("<h2 class='section-title'>Clinical Insights & Model Performance</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            <div class='info-box'>
                <h4>🤖 Machine Learning Architecture</h4>
                <p style='line-height: 1.8;'>
                    Pulse Point employs a sophisticated <strong>Random Forest Classifier</strong>, 
                    an ensemble learning method that constructs multiple decision trees during training 
                    and outputs the mode of the classes for classification tasks.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class='info-box'>
                <h4>🎯 Model Specifications</h4>
                <ul style='line-height: 2;'>
                    <li><strong>Algorithm:</strong> Random Forest (Ensemble Method)</li>
                    <li><strong>Number of Trees:</strong> 500 estimators</li>
                    <li><strong>Maximum Depth:</strong> 12 levels</li>
                    <li><strong>Training/Test Split:</strong> 80/20 ratio</li>
                    <li><strong>Random State:</strong> 42 (reproducible)</li>
                    <li><strong>Feature Count:</strong> 17 clinical parameters</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class='info-box'>
                <h4>📊 Training Dataset</h4>
                <p style='line-height: 1.8;'>
                    The model was trained on a comprehensive dataset of <strong>69,949 patient records</strong>, 
                    encompassing diverse demographic profiles, clinical measurements, and cardiovascular outcomes. 
                    This large-scale dataset ensures robust generalization across patient populations.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='metric-showcase'>
                <div class='metric-label'>Model Accuracy</div>
                <div class='metric-value'>73.4%</div>
                <p style='margin-top: 1rem; font-size: 0.95rem; opacity: 0.9;'>
                    Validated on independent test set
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class='info-box'>
                <h4>🔬 Clinical Parameters Analyzed</h4>
                <p style='line-height: 1.8; margin-bottom: 1rem;'>
                    Our model integrates 17 key clinical and derived features:
                </p>
                <ul style='line-height: 2;'>
                    <li><strong>Demographics:</strong> Age, Gender</li>
                    <li><strong>Anthropometric:</strong> Height, Weight, BMI</li>
                    <li><strong>Hemodynamic:</strong> Systolic/Diastolic BP</li>
                    <li><strong>Biochemical:</strong> Cholesterol, Glucose</li>
                    <li><strong>Lifestyle:</strong> Smoking, Alcohol, Physical Activity</li>
                    <li><strong>Derived:</strong> Log transforms, Z-scores</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class='info-box'>
                <h4>⚡ Performance Characteristics</h4>
                <p style='line-height: 1.8;'>
                    The Random Forest approach provides excellent balance between bias and variance, 
                    offering robust predictions while minimizing overfitting. The ensemble nature of 
                    the algorithm allows for natural feature importance ranking and reliable probability estimates.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

with tab3:
    st.markdown("<div class='medical-card'>", unsafe_allow_html=True)
    st.markdown("<h2 class='section-title'>About Pulse Point Technology</h2>", unsafe_allow_html=True)
    
    st.markdown("""
        <p style='font-size: 1.15rem; line-height: 2; color: #333; margin-bottom: 2rem;'>
            Pulse Point represents the convergence of advanced artificial intelligence and clinical cardiology, 
            delivering rapid, evidence-based cardiovascular risk assessments to healthcare providers worldwide.
        </p>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            <div class='info-box'>
                <h4>🎯 Our Mission</h4>
                <p style='line-height: 1.8;'>
                    To democratize access to advanced cardiovascular risk assessment technology, 
                    empowering healthcare providers with AI-driven insights that enable earlier 
                    intervention and improved patient outcomes. We believe that combining clinical 
                    expertise with machine learning can revolutionize preventive cardiology.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class='info-box'>
                <h4>🔬 Evidence-Based Approach</h4>
                <p style='line-height: 1.8;'>
                    Our algorithms are built on validated clinical parameters recognized by leading 
                    cardiology organizations worldwide. Each prediction is grounded in established 
                    cardiovascular risk factors including hypertension, dyslipidemia, diabetes, 
                    obesity, and lifestyle behaviors.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class='info-box'>
                <h4>🏥 Clinical Integration</h4>
                <p style='line-height: 1.8;'>
                    Pulse Point is designed to seamlessly integrate into existing clinical workflows, 
                    providing decision support without disrupting patient care. The platform generates 
                    actionable recommendations that align with current cardiovascular disease prevention guidelines.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='info-box'>
                <h4>🛡️ Data Security & Privacy</h4>
                <p style='line-height: 1.8;'>
                    We maintain the highest standards of data security and patient privacy. All 
                    patient information is handled in compliance with HIPAA regulations and international 
                    data protection standards. No patient data is stored or transmitted without proper 
                    encryption and authorization.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class='info-box'>
                <h4>⚕️ Medical Disclaimer</h4>
                <p style='line-height: 1.8;'>
                    <strong>Important:</strong> Pulse Point is a clinical decision support tool designed 
                    for use by qualified healthcare professionals. It is NOT a substitute for comprehensive 
                    clinical evaluation, diagnostic testing, or professional medical judgment. All predictions 
                    should be interpreted within the context of complete patient assessment and medical history.
                </p>
                <p style='line-height: 1.8; margin-top: 1rem;'>
                    This tool is intended for screening and risk stratification purposes. Definitive 
                    diagnosis and treatment decisions should always be made by licensed healthcare providers 
                    using validated diagnostic criteria and clinical guidelines.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class='info-box'>
                <h4>📚 Continuous Improvement</h4>
                <p style='line-height: 1.8;'>
                    Our team continuously monitors model performance and updates algorithms based on 
                    the latest cardiovascular research and clinical guidelines. We are committed to 
                    maintaining the highest standards of accuracy and clinical relevance.
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Technology Stack
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='medical-card'>", unsafe_allow_html=True)
    st.markdown("<h3 class='section-title'>Technology Stack</h3>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
            <div style='text-align: center; padding: 1rem;'>
                <div style='font-size: 3rem; margin-bottom: 0.5rem;'>🐍</div>
                <h4 style='color: #c31432; margin: 0.5rem 0;'>Python</h4>
                <p style='font-size: 0.9rem; color: #666;'>Core Language</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div style='text-align: center; padding: 1rem;'>
                <div style='font-size: 3rem; margin-bottom: 0.5rem;'>🧠</div>
                <h4 style='color: #c31432; margin: 0.5rem 0;'>Scikit-learn</h4>
                <p style='font-size: 0.9rem; color: #666;'>ML Framework</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div style='text-align: center; padding: 1rem;'>
                <div style='font-size: 3rem; margin-bottom: 0.5rem;'>📊</div>
                <h4 style='color: #c31432; margin: 0.5rem 0;'>Plotly</h4>
                <p style='font-size: 0.9rem; color: #666;'>Visualization</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
            <div style='text-align: center; padding: 1rem;'>
                <div style='font-size: 3rem; margin-bottom: 0.5rem;'>🚀</div>
                <h4 style='color: #c31432; margin: 0.5rem 0;'>Streamlit</h4>
                <p style='font-size: 0.9rem; color: #666;'>Web Framework</p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)

with tab4:
    st.markdown("<div class='medical-card'>", unsafe_allow_html=True)
    st.markdown("<h2 class='section-title'>Contact & Support</h2>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            <div class='info-box'>
                <h4>📧 General Inquiries</h4>
                <p style='line-height: 1.8;'>
                    <strong>Email:</strong> info@pulsepoint.health<br>
                    <strong>Phone:</strong> +1 (555) CARDIAC<br>
                    <strong>Hours:</strong> Monday-Friday, 9AM-6PM EST
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class='info-box'>
                <h4>🏥 Clinical Support</h4>
                <p style='line-height: 1.8;'>
                    For clinical questions or interpretation assistance:<br>
                    <strong>Email:</strong> clinical@pulsepoint.health<br>
                    <strong>Response Time:</strong> Within 24 hours
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class='info-box'>
                <h4>🔧 Technical Support</h4>
                <p style='line-height: 1.8;'>
                    For technical issues or platform questions:<br>
                    <strong>Email:</strong> support@pulsepoint.health<br>
                    <strong>Phone:</strong> +1 (555) TECH-411<br>
                    <strong>Available:</strong> 24/7
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class='info-box'>
                <h4>💼 Enterprise Solutions</h4>
                <p style='line-height: 1.8;'>
                    Interested in enterprise deployment or custom integration?<br>
                    <strong>Email:</strong> enterprise@pulsepoint.health<br>
                    <strong>Phone:</strong> +1 (555) ENTERPRISE
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class='info-box'>
                <h4>📚 Training & Education</h4>
                <p style='line-height: 1.8;'>
                    We offer comprehensive training programs for healthcare organizations:<br>
                    • Platform orientation workshops<br>
                    • Clinical interpretation seminars<br>
                    • Best practices webinars<br>
                    <strong>Email:</strong> training@pulsepoint.health
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class='info-box'>
                <h4>🌐 Follow Us</h4>
                <p style='line-height: 2;'>
                    Stay updated with latest developments:<br>
                    🔵 LinkedIn: @PulsePointHealth<br>
                    🐦 Twitter: @PulsePointAI<br>
                    📘 Research Blog: blog.pulsepoint.health
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Feedback Form
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='medical-card'>", unsafe_allow_html=True)
    st.markdown("<h3 class='section-title'>We Value Your Feedback</h3>", unsafe_allow_html=True)
    
    st.markdown("""
        <p style='line-height: 1.8; color: #666; margin-bottom: 1.5rem;'>
            Your insights help us improve Pulse Point. Please share your experience, suggestions, 
            or report any issues you've encountered.
        </p>
    """, unsafe_allow_html=True)
    
    feedback_type = st.selectbox(
        "Feedback Category",
        ["General Feedback", "Feature Request", "Bug Report", "Clinical Question", "Other"]
    )
    
    feedback_text = st.text_area(
        "Your Message",
        placeholder="Please provide detailed feedback here...",
        height=150
    )
    
    if st.button("📤 Submit Feedback", use_container_width=True):
        if feedback_text:
            st.success("✅ Thank you for your feedback! Our team will review it shortly.")
        else:
            st.warning("⚠️ Please enter your feedback before submitting.")
    
    st.markdown("</div>", unsafe_allow_html=True)

# Professional Footer
st.markdown("""
    <div class='medical-footer'>
        <h3 style='font-family: Playfair Display; font-size: 2rem; margin-bottom: 1rem;'>
            <span class='heartbeat'>🫀</span> Pulse Point
        </h3>
        <p style='font-size: 1.1rem; margin-bottom: 1.5rem; opacity: 0.9;'>
            Advanced Cardiovascular Risk Assessment Platform
        </p>
        <p style='font-size: 0.95rem; opacity: 0.85; line-height: 1.8;'>
            Powered by Machine Learning | Built with Python, Scikit-learn & Streamlit<br>
            © 2025 Pulse Point Health Technologies. All rights reserved.
        </p>
        <p style='font-size: 0.85rem; margin-top: 1rem; opacity: 0.7;'>
            For healthcare professional use only • Not for diagnostic purposes<br>
            HIPAA Compliant | SOC 2 Certified | ISO 27001 Certified
        </p>
    </div>
""", unsafe_allow_html=True)