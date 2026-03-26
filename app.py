import streamlit as st
import numpy as np
import pickle

# ---------- LOAD MODEL ----------
try:
    with open("bestmodel.pkl", "rb") as f:
        model = pickle.load(f)
except:
    st.error("❌ Model not found. Please check model.pkl")
    st.stop()

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="Mobile Price Classifier", page_icon="📱", layout="wide")

# ---------- TITLE ----------
st.markdown("""
<h1 style='text-align: center; font-size: 42px;'>
📱 Smart Mobile Price Segmentation System
</h1>

<p style='text-align: center; font-size:18px; color: gray;'>
AI-powered classification tool that categorizes smartphones into price segments based on specifications
</p>
""", unsafe_allow_html=True)

st.divider()

# ---------- INPUT SECTION ----------
st.subheader("🔧 Select Mobile Specifications")

col1, col2, col3 = st.columns(3)

# ---------- COLUMN 1 (CORE + CONNECTIVITY) ----------
with col1:
    st.markdown("### 📡 Connectivity & Basics")

    blue = st.toggle("📶 Bluetooth")
    dual_sim = st.toggle("📱 Dual SIM")
    three_g = st.toggle("📡 3G Support")
    four_g = st.toggle("📡 4G Support")
    wifi = st.toggle("📶 WiFi")

    st.markdown("---")

    battery_power = st.slider("🔋 Battery (mAh)", 500, 2000)
    talk_time = st.slider("📞 Battery Backup (hrs)", 2, 20)


# ---------- COLUMN 2 (HARDWARE) ----------
with col2:
    st.markdown("### ⚙️ Hardware Specs")

    clock_speed = st.slider("⚡ Clock Speed (GHz)", 0.5, 3.0)
    n_cores = st.slider("🧠 CPU Cores", 1, 8)

    ram_gb = st.slider("🚀 RAM (GB)", 0.5, 4.0, step=0.5)
    ram = int(ram_gb * 1000)

    int_memory = st.slider("💾 Storage (GB)", 2, 64)
    mobile_wt = st.slider("⚖️ Weight (grams)", 80, 200)
    m_dep = st.slider("📏 Thickness (cm)", 0.1, 1.0)


# ---------- COLUMN 3 (DISPLAY + CAMERA) ----------
with col3:
    st.markdown("### 🖥 Display & Camera")

    px_height = st.slider("🖥 Resolution Height", 0, 2000)
    px_width = st.slider("🖥 Resolution Width", 500, 2000)

    sc_h = st.slider("📐 Screen Height", 5, 20)
    sc_w = st.slider("📐 Screen Width", 0, 20)

    pc = st.slider("📷 Rear Camera (MP)", 0, 20)
    fc = st.slider("🤳 Front Camera (MP)", 0, 20)

    touch_screen = st.toggle("👆 Touch Screen")

st.divider()

# ---------- INPUT ARRAY ----------
input_data = np.array([[battery_power, int(blue), clock_speed, int(dual_sim), fc, int(four_g),
                        int_memory, m_dep, mobile_wt, n_cores, pc,
                        px_height, px_width, ram, sc_h, sc_w,
                        talk_time, int(three_g), int(touch_screen), int(wifi)]])

# ---------- PREDICTION ----------
if st.button("🔍 Classify Price Segment", use_container_width=True):

    prediction = model.predict(input_data)[0]

    # 🔥 IMPROVED LABELS
    price_dict = {
        0: "Budget 📉",
        1: "Mid-Range 💰",
        2: "Premium 💵",
        3: "Flagship 💎"
    }

    result = price_dict[prediction]

    # ---------- OUTPUT ----------
    st.markdown(
        f"""
        <div style="
            background: linear-gradient(to right, #1e3c72, #2a5298);
            padding:20px;
            border-radius:12px;
            text-align:center;
            font-size:26px;
            font-weight:bold;
            color:white;">
            🎯 Predicted Category: {result}
        </div>
        """,
        unsafe_allow_html=True
    )