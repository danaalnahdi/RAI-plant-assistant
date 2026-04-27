import streamlit as st
from PIL import Image
import time
import numpy as np # أضفنا مكتبة الأرقام للتحليل

st.set_page_config(
    page_title="RAI | Smart Plant Assistant",
    page_icon="RAI",
    layout="wide"
)

# --- دالة التحليل الذكي (المحاكاة) ---
def analyze_plant_logic(img):
    # تحويل الصورة لمصفوفة أرقام للتحليل اللوني
    img_array = np.array(img.convert('RGB'))
    
    # حساب متوسط الألوان
    avg_green = np.mean(img_array[:, :, 1])
    avg_red = np.mean(img_array[:, :, 0])
    
    # منطق التحليل بناءً على تركيز لون الكلوروفيل (الأخضر)
    if avg_green > avg_red + 15:
        return "Healthy", 96
    elif avg_green > avg_red + 5:
        return "Slightly Dry", 89
    else:
        return "Needs Water", 94

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;800&display=swap');

* {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: var(--background-color);
    color: var(--text-color);
}

h1, h2, h3, h4, h5, h6, p, span, div, label {
    color: var(--text-color) !important;
}

/* Hero Animation */
@keyframes heroMove {
    0% { background-position: center; }
    50% { background-position: top; }
    100% { background-position: center; }
}

.hero {
    padding: 38px;
    border-radius: 28px;
    background:
        linear-gradient(135deg, rgba(11,61,46,0.88), rgba(14,124,102,0.80)),
        url("https://images.unsplash.com/photo-1501004318641-b39e6451bec6");
    background-size: cover;
    background-position: center;
    animation: heroMove 10s ease-in-out infinite;
    box-shadow: 0 20px 45px rgba(0,0,0,0.25);
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 62px;
    font-weight: 800;
    margin-bottom: 5px;
    color: #FFFFFF !important;
}

.hero h3 {
    font-size: 24px;
    font-weight: 500;
    color: #EFFFFB !important;
}

.hero p {
    font-size: 17px;
    color: #F5FFFD !important;
}

/* Fade Animation */
@keyframes fadeUp {
    from {
        opacity: 0;
        transform: translateY(18px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.fade-in {
    animation: fadeUp 0.8s ease forwards;
}

/* Cards */
.card {
    padding: 25px;
    border-radius: 24px;
    background: var(--secondary-background-color);
    box-shadow: 0 12px 35px rgba(0,0,0,0.12);
    border: 1px solid rgba(128,128,128,0.20);
    margin-bottom: 18px;
}

.assistant-box {
    padding: 25px;
    border-radius: 24px;
    background: var(--secondary-background-color);
    box-shadow: 0 12px 30px rgba(0,0,0,0.12);
}

.metric-card {
    padding: 22px;
    border-radius: 22px;
    background: var(--secondary-background-color);
    box-shadow: 0 8px 24px rgba(0,0,0,0.12);
    text-align: center;
    border: 1px solid rgba(128,128,128,0.15);
}

.big-number {
    font-size: 34px;
    font-weight: 800;
}

.small-label {
    font-size: 14px;
    color: #6B7280 !important;
}

/* Sidebar */
.sidebar-title {
    font-size: 26px;
    font-weight: 800;
}

[data-testid="stSidebar"] {
    background: var(--secondary-background-color);
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: var(--secondary-background-color);
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: var(--text-color) !important;
}

[data-testid="stMetricLabel"] {
    color: var(--text-color) !important;
}

[data-testid="stMetricDelta"] {
    color: #0E7C66 !important;
}
</style>
""", unsafe_allow_html=True)

# Default values before upload
plant_status = "Waiting"
water_amount = 0
confidence = 0
risk_level = "Not Checked"
risk_color = "#0E7C66"
risk_bg = "#E7F8EF"
water_saved = "38%"
next_check = "24h"
recommendation = "Upload a plant image and I will provide a smart watering recommendation."

# Hero Section
st.markdown("""
<div class="hero">
    <h1>RAI</h1>
    <h3>Responsible AI for Irrigation</h3>
    <p>Think before you water. RAI analyzes plant images, understands their condition, and recommends the right amount of water to reduce waste.</p>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns([1.1, 1])

with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("Plant Image Analysis")
    st.write("Upload a plant image and let RAI act as your smart plant assistant.")

    uploaded_file = st.file_uploader(
        "Upload plant image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Plant Image", use_container_width=True)

    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("AI Assistant Preview")

    if uploaded_file:
        with st.spinner("Analyzing your plant..."):
            time.sleep(1.5) # محاكاة وقت التحليل
            # استدعاء دالة التحليل الحقيقية هنا
            plant_status, confidence = analyze_plant_logic(image)

        if plant_status == "Healthy":
            water_amount = 0
            risk_level = "Low"
            risk_color = "#0B7A3B"
            risk_bg = "#DDF8EA"
            water_saved = "52%"
            next_check = "24h"
            recommendation = "Your plant looks healthy. No watering is needed right now."

        elif plant_status == "Slightly Dry":
            water_amount = 150
            risk_level = "Medium"
            risk_color = "#A96A00"
            risk_bg = "#FFF2C6"
            water_saved = "41%"
            next_check = "12h"
            recommendation = f"Your plant is slightly dry. Add around {water_amount} ml of water today."

        else:
            water_amount = 250
            risk_level = "High"
            risk_color = "#B42318"
            risk_bg = "#FFE6E6"
            water_saved = "34%"
            next_check = "6h"
            recommendation = f"Your plant needs water. Add around {water_amount} ml carefully and avoid overwatering."

        st.markdown(f"""
        <div class="fade-in">
            <div style="
                padding: 15px 20px;
                border-radius: 18px;
                background: {risk_bg};
                color: {risk_color} !important;
                font-weight: 700;
                margin-bottom: 18px;
            ">
                Plant Status: {plant_status}
            </div>

            <div class="assistant-box" style="border-left: 7px solid {risk_color};">
                <h4>RAI Recommendation</h4>
                <p>{recommendation}</p>
                <p><b>Recommended Water:</b> {water_amount} ml</p>
                <p><b>Confidence:</b> {confidence}%</p>
                <p><b>Tip:</b> Check the plant again after the suggested time to avoid unnecessary water use.</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="assistant-box" style="border-left: 7px solid #0E7C66;">
            <h4>Hello, I’m RAI</h4>
            <p>Upload a plant image and I will provide a smart watering recommendation.</p>
            <p><b>Goal:</b> Less water waste, healthier plants.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

# Sidebar Dashboard
with st.sidebar:
    st.markdown('<div class="sidebar-title">RAI Dashboard</div>', unsafe_allow_html=True)
    st.write("Smart overview for today")
    st.markdown("---")

    st.markdown(f"""
    <div class="metric-card">
        <div style="font-size: 18px;">Water</div>
        <div class="big-number" style="color:#0E7C66 !important;">{water_saved}</div>
        <div class="small-label">Estimated Water Saving</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="metric-card">
        <div style="font-size: 18px;">Health</div>
        <div class="big-number" style="color:{risk_color} !important;">{plant_status}</div>
        <div class="small-label">Plant Condition</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="metric-card">
        <div style="font-size: 18px;">Risk</div>
        <div class="big-number" style="color:{risk_color} !important;">{risk_level}</div>
        <div class="small-label">Overwatering Risk</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="metric-card">
        <div style="font-size: 18px;">Check</div>
        <div class="big-number" style="color:#0E7C66 !important;">{next_check}</div>
        <div class="small-label">Next Plant Check</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.info("RAI helps reduce random watering by giving image-based plant care recommendations.")

st.write("")

st.subheader("Smart Irrigation Insights")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="big-number" style="color:#0E7C66 !important;">{water_saved}</div>
        <div class="small-label">Estimated Water Saving</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="big-number" style="color:{risk_color} !important;">{risk_level}</div>
        <div class="small-label">Overwatering Risk</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="big-number" style="color:#0E7C66 !important;">{next_check}</div>
        <div class="small-label">Next Plant Check</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="big-number" style="color:#0E7C66 !important;">AI</div>
        <div class="small-label">Image-Based Decision</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

st.markdown("""
<div class="card">
    <h3>Why RAI?</h3>
    <p>
    RAI transforms plant care from random watering into smart, image-based irrigation.
    It helps users know when to water, how much water to use, and how to protect plants while reducing unnecessary water consumption.
    </p>
</div>
""", unsafe_allow_html=True)