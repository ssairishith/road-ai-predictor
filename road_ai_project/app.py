import streamlit as st
import joblib
import numpy as np

# Load the model
model = joblib.load("road_model.pkl")

# Custom CSS for infrastructure theme (blue, gray, white)
st.markdown("""
    <style>
    .main-header {
        color: #1e3a8a; /* Dark blue */
        font-size: 2.5em;
        font-weight: bold;
        text-align: center;
        margin-bottom: 20px;
    }
    .sub-header {
        color: #374151; /* Gray */
        font-size: 1.5em;
        text-align: center;
        margin-bottom: 30px;
    }
    .info-box {
        background-color: #f3f4f6; /* Light gray */
        border-left: 5px solid #1e3a8a; /* Dark blue */
        padding: 15px;
        margin: 10px 0;
        border-radius: 5px;
    }
    .prediction-result {
        background-color: #dbeafe; /* Light blue */
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        font-size: 1.2em;
        font-weight: bold;
        color: #1e3a8a;
    }
    .sidebar-content {
        background-color: #f9fafb; /* Very light gray */
        padding: 15px;
        border-radius: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

# Main header
st.markdown('<div class="main-header">🚧 AI-Powered Civil Infrastructure Assessment</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Evaluating Road Safety and Condition Using Machine Learning</div>', unsafe_allow_html=True)

# Sidebar with educational content
with st.sidebar:
    st.markdown('<div class="sidebar-content">', unsafe_allow_html=True)
    st.header("📚 Learn About AI in Civil Infrastructure")
    
    st.markdown("""
    <div class="info-box">
    <strong>What is this app?</strong><br>
    This tool uses Artificial Intelligence (AI) and Machine Learning (ML) to assess road conditions based on key factors. 
    It helps civil engineers and transportation authorities predict potential hazards and prioritize maintenance, 
    ultimately improving road safety for everyone.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    <strong>How AI Helps Infrastructure:</strong><br>
    • <strong>Predictive Maintenance:</strong> Identify roads needing repair before major issues occur<br>
    • <strong>Safety Assessment:</strong> Evaluate if roads are safe for driving based on real-time data<br>
    • <strong>Resource Allocation:</strong> Help governments allocate budgets for infrastructure improvements<br>
    • <strong>Data-Driven Decisions:</strong> Use historical and sensor data for accurate predictions
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    <strong>About the Model:</strong><br>
    This ML model analyzes factors like traffic volume, road age, rainfall, crack length, and potholes 
    to predict road condition. It was trained on historical infrastructure data to provide reliable assessments.
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-box">
    <strong>Road Safety Tips:</strong><br>
    • Always obey speed limits, especially on unfamiliar roads<br>
    • Watch for potholes, cracks, and uneven surfaces<br>
    • Report road hazards to local authorities<br>
    • Use caution during bad weather conditions
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Main content
st.header("🔍 Road Condition Assessment Tool")

st.markdown("""
Enter the details below to get an AI-powered assessment of the road's condition. 
This can help determine if the road is safe for travel and needs maintenance.
""")

# Input section with descriptions
col1, col2 = st.columns(2)

with col1:
    st.subheader("Road Characteristics")
    traffic = st.number_input(
        "Traffic Volume (vehicles/hour)", 
        min_value=0, 
        help="Average number of vehicles passing per hour. Higher traffic can accelerate wear."
    )
    age = st.number_input(
        "Road Age (Years)", 
        min_value=0, 
        help="How old is the road? Older roads are more prone to damage."
    )
    rainfall = st.number_input(
        "Recent Rainfall (mm)", 
        min_value=0.0, 
        help="Amount of rainfall in the last 24 hours. Water can exacerbate cracks and potholes."
    )

with col2:
    st.subheader("Damage Indicators")
    crack = st.number_input(
        "Crack Length (meters)", 
        min_value=0.0, 
        help="Total length of visible cracks on the road surface."
    )
    potholes = st.number_input(
        "Number of Potholes", 
        min_value=0, 
        help="Count of potholes observed. Potholes indicate significant surface degradation."
    )

# Prediction button and result
if st.button("🚀 Assess Road Condition", help="Click to run the AI analysis"):
    if traffic == 0 and age == 0 and rainfall == 0 and crack == 0 and potholes == 0:
        st.warning("Please enter at least some road data for assessment.")
    else:
        input_data = np.array([[traffic, age, rainfall, crack, potholes]])
        prediction = model.predict(input_data)
        
        st.markdown('<div class="prediction-result">', unsafe_allow_html=True)
        st.success(f"🛣️ Predicted Road Condition: {prediction[0]}")
        
        # Provide interpretation based on prediction
        if "Good" in str(prediction[0]) or "Excellent" in str(prediction[0]):
            st.info("✅ This road appears to be in good condition. Continue regular maintenance checks.")
        elif "Fair" in str(prediction[0]):
            st.warning("⚠️ This road shows signs of wear. Consider scheduling inspections and minor repairs.")
        else:
            st.error("🚨 This road may be hazardous. Immediate assessment and repairs are recommended for safety.")
        
        st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #6b7280;">
    <em>Empowering safer roads through AI-driven civil infrastructure management</em><br>
    <small>Built with Streamlit and Machine Learning</small>
</div>
""", unsafe_allow_html=True)
