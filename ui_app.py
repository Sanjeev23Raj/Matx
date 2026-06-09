import streamlit as st
import requests
from PIL import Image
import joblib
import numpy as np
import io

# -------------------------------------------------------------
# ⚙️ CONFIGURATION & SETUP
# -------------------------------------------------------------
st.set_page_config(layout="wide", page_title="Architect AI", page_icon="🏗️")

# --- CUSTOM CSS: PREMIUM DARK GLASSMORPHISM THEME ---
st.markdown("""
<style>
/* Import Google Fonts */
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;800&family=Inter:wght@400;500;700&display=swap');

/* Global settings */
html, body, [class*="css"]  {
    font-family: 'Inter', sans-serif;
}

h1, h2, h3 {
    font-family: 'Outfit', sans-serif;
}

/* Deep modern background */
.stApp {
    background: radial-gradient(circle at 10% 20%, rgb(33, 41, 54) 0%, rgb(15, 23, 42) 90%);
    color: #e2e8f0;
}

/* Main glowing title */
h1 {
    font-weight: 800;
    font-size: 3rem !important;
    background: -webkit-linear-gradient(45deg, #38bdf8, #818cf8, #c084fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    text-align: center;
    margin-bottom: -15px;
    padding-bottom: 20px;
}

.stMarkdown p {
    font-size: 1.1rem;
    color: #94a3b8;
}

/* Form Container Styling */
div[data-testid="stForm"] {
    background: rgba(30, 41, 59, 0.5);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border-radius: 16px;
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 4px 30px rgba(0, 0, 0, 0.3);
    padding: 30px;
}

/* Input Fields styling */
.stTextInput>div>div>input, .stNumberInput input, .stSelectbox>div>div>div {
    background-color: rgba(15, 23, 42, 0.6) !important;
    color: white !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 8px !important;
}

.stTextInput>div>div>input:focus, .stNumberInput input:focus {
    border-color: #38bdf8 !important;
    box-shadow: 0 0 10px rgba(56, 189, 248, 0.3) !important;
}

/* Primary Button with hover glow */
div.stButton > button:first-child {
    background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 30px;
    font-weight: 700;
    letter-spacing: 1px;
    text-transform: uppercase;
    box-shadow: 0 4px 15px rgba(99, 102, 241, 0.4);
    transition: all 0.3s ease;
    width: 100%;
}

div.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(168, 85, 247, 0.6);
    background: linear-gradient(135deg, #a855f7 0%, #6366f1 100%);
    color: white;
}

/* Alert boxes */
div[data-testid="stAlert"] {
    background: rgba(56, 189, 248, 0.05);
    border: 1px solid rgba(56, 189, 248, 0.2);
    border-left: 5px solid #38bdf8;
    color: #e2e8f0;
    border-radius: 8px;
}

/* Metrics Styling (The Big Numbers) */
div[data-testid="stMetricValue"] {
    font-size: 2.2rem;
    font-weight: 800;
    background: -webkit-linear-gradient(45deg, #fede6b, #f87171);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

div[data-testid="stMetricLabel"] {
    font-size: 1rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    color: #cbd5e1;
}

/* Results section containers */
.result-card {
    background: rgba(30, 41, 59, 0.6);
    backdrop-filter: blur(10px);
    border-radius: 15px;
    border: 1px solid rgba(255, 255, 255, 0.05);
    padding: 20px;
    margin-top: 10px;
}
</style>
""", unsafe_allow_html=True)

# Load trained Machine Learning model
try:
    model = joblib.load("model.pkl")
    model_loaded = True
except Exception as e:
    model_loaded = False
    st.error(f"Could not load ML model (model.pkl). Make sure it is saved in the directory. Error: {e}")

# Stable Diffusion API Details
API_KEY = ""  # Using the API key from stbd.py
API_URL = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
headers = {"Authorization": f"Bearer {API_KEY}"}

# -------------------------------------------------------------
# 📍 PRICING LOGIC
# -------------------------------------------------------------
def get_dynamic_price(location):
    base_prices = {
        "chennai": (410, 58000, 1100, 8),
        "mumbai": (430, 60000, 1400, 9),
        "delhi": (390, 56000, 1200, 7),
        "bangalore": (420, 59000, 1300, 8)
    }
    cement, steel, sand, brick = base_prices.get(location.lower(), (400, 58000, 1200, 8))
    
    # Small fluctuation based on market conditions
    cement *= np.random.uniform(0.98, 1.02)
    steel *= np.random.uniform(0.98, 1.02)
    sand *= np.random.uniform(0.98, 1.02)
    brick *= np.random.uniform(0.98, 1.02)
    
    return cement, steel, sand, brick

# -------------------------------------------------------------
# 🖼️ IMAGE GENERATION LOGIC
# -------------------------------------------------------------
def generate_image(prompt):
    response = requests.post(API_URL, headers=headers, json={"inputs": prompt})
    if response.status_code == 200:
        return response.content
    else:
        st.error(f"Image Generation Failed: {response.text}")
        return None

# -------------------------------------------------------------
# 🖥️ STREAMLIT USER INTERFACE
# -------------------------------------------------------------
st.markdown("<h1>✨ Architect AI Engine</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Empowering smart construction planning through Visual AI and Data-Driven Cost Estimation.</p>", unsafe_allow_html=True)

st.write("")
st.info("📊 **Data Source Disclaimer:** Note that for the Material Overload Predictor, the underlying pricing and estimation data is proprietary data originally sourced from **BuildMax Analytics Corp** (simulated).")
st.write("")

# Input Query Section
with st.form("project_input_form"):
    st.markdown("### 📋 Define Project Parameters")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        plot_area = st.number_input("Plot Area (sq. ft)", min_value=500.0, value=1500.0, step=100.0)
    with col2:
        floors = st.number_input("Number of Floors", min_value=1, max_value=20, value=2)
    with col3:
        parking = st.number_input("Parking Spaces", min_value=0, max_value=5, value=1)
    with col4:
        location = st.selectbox("Construction City", ["Chennai", "Mumbai", "Delhi", "Bangalore"])
    
    st.markdown("<br>", unsafe_allow_html=True)
    image_prompt = st.text_input("🎨 Visual Prompt (Describe your dream building)", 
                                 placeholder="e.g. A futuristic glass office in Tokyo, photorealistic, 8k... (Type anything you want!)")
    
    st.markdown("<br>", unsafe_allow_html=True)
    submitted = st.form_submit_button("🚀 GENERATE VISUALIZATIONS & PREDICT COST")

st.write("")
st.write("")

# Results Section - Two Halves
if submitted:
    
    left_col, right_col = st.columns([1, 1], gap="large")
    
    # ==========================================
    # 🖼️ LEFT HALF: IMAGE GENERATION
    # ==========================================
    with left_col:
        st.markdown("<div class='result-card'>", unsafe_allow_html=True)
        st.markdown("### 🏛️ AI Architectural Concept")
        
        if not image_prompt.strip():
            st.warning("⚠️ **Image Generation Skipped:** Please enter a visual prompt to generate the building concept.")
        else:
            with st.spinner("Rendering visualization using Stable Diffusion..."):
                image_bytes = generate_image(image_prompt)
                if image_bytes:
                    image = Image.open(io.BytesIO(image_bytes))
                    st.image(image, width="stretch")
                    
                    # Option to download the generated image
                    st.download_button(
                        label="📥 Download Concept Art",
                        data=image_bytes,
                        file_name="architect_concept.png",
                        mime="image/png"
                    )
        st.markdown("</div>", unsafe_allow_html=True)

    # ==========================================
    # 💰 RIGHT HALF: COST PREDICTION
    # ==========================================
    with right_col:
        st.markdown("<div class='result-card'>", unsafe_allow_html=True)
        st.markdown("### 💼 Construction Cost Predictor")
        
        if model_loaded:
            with st.spinner("Calculating material requirements and dynamic pricing..."):
                # Feature engineering mirroring the backend logic
                total_area = plot_area * floors
                area_per_floor = plot_area / (floors + 1e-5)
                is_large_plot = int(plot_area > 2000)

                input_data = [[
                    plot_area, floors, parking, total_area, area_per_floor, is_large_plot
                ]]
                
                try:
                    # Model Prediction
                    pred = model.predict(input_data)[0]
                    cement, steel, sand, bricks = pred
                    
                    # Fetching dynamic pricing
                    cement_p, steel_p, sand_p, brick_p = get_dynamic_price(location)

                    # Cost calculations
                    cement_cost = cement * cement_p
                    steel_cost = steel * steel_p
                    sand_cost = sand * sand_p
                    brick_cost = bricks * brick_p

                    total_cost = cement_cost + steel_cost + sand_cost + brick_cost
                    
                    # GRAND TOTAL
                    st.success(f"### 🏷️ Total Estimated Cost: ₹ {int(total_cost):,}")
                    st.write("")
                    
                    # METRICS GRID
                    m1, m2 = st.columns(2)
                    m1.metric(label="Cement Required", value=f"{int(cement)} Bags")
                    m2.metric(label="Steel Required", value=f"{round(steel, 2)} Tons")
                    
                    st.write("")
                    
                    m3, m4 = st.columns(2)
                    m3.metric(label="Sand Required", value=f"{round(sand, 2)} Tons")
                    m4.metric(label="Bricks Required", value=f"{int(bricks):,} Units")
                    
                    st.write("")
                    # Expandable detailed breakdown
                    with st.expander("📊 View Detailed Pricing Breakdown"):
                        st.markdown(f"""
                        * **Cement:** ₹{int(cement_p):,} / bag ➡️ **₹{int(cement_cost):,}**
                        * **Steel:** ₹{int(steel_p):,} / ton ➡️ **₹{int(steel_cost):,}**
                        * **Sand:** ₹{int(sand_p):,} / ton ➡️ **₹{int(sand_cost):,}**
                        * **Bricks:** ₹{int(brick_p):,} / unit ➡️ **₹{int(brick_cost):,}**
                        """)
                except Exception as e:
                    st.error(f"Prediction Error: {e}")
        else:
             st.warning("Cannot calculate costs because `model.pkl` is missing or corrupted.")
        
        st.markdown("</div>", unsafe_allow_html=True)
