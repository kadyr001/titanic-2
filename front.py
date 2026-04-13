import streamlit as st
import requests

st.set_page_config(
    page_title="Titanic AI Oracle",
    page_icon="🌌",
    layout="centered"
)

# ===== ✨ ANIME / FANTASY CSS =====
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Orbitron', sans-serif;
}

/* 🌌 Background */
.stApp {
    background: radial-gradient(circle at top, #1a0033, #000010);
    color: white;
}

/* 🧊 Title glow */
h1 {
    text-align: center;
    font-size: 40px;
    color: #ffffff;
    text-shadow: 0 0 10px #8a2be2, 0 0 20px #ff00ff;
}

/* 📦 Card */
div[data-testid="stForm"] {
    background: rgba(20, 20, 40, 0.6);
    padding: 20px;
    border-radius: 20px;
    box-shadow: 0 0 25px rgba(138, 43, 226, 0.4);
    border: 1px solid rgba(255, 0, 255, 0.2);
}

/* 🎛 Inputs */
input, selectbox {
    border-radius: 10px !important;
}

/* 🔮 Button magic */
.stButton>button {
    width: 100%;
    background: linear-gradient(90deg, #ff00ff, #8a2be2, #00ffff);
    color: white;
    font-size: 18px;
    border-radius: 12px;
    border: none;
    padding: 12px;
    box-shadow: 0 0 15px #ff00ff;
    transition: 0.3s;
}

.stButton>button:hover {
    transform: scale(1.03);
    box-shadow: 0 0 25px #00ffff;
}

/* 💀 Result box */
.stSuccess {
    background: rgba(0,255,100,0.1);
    border: 1px solid #00ff88;
}

.stError {
    background: rgba(255,0,80,0.1);
    border: 1px solid #ff0055;
}

</style>
""", unsafe_allow_html=True)

# ===== TITLE =====
st.title("🌌 Titanic AI Oracle")

api_url = "http://127.0.0.1:8000/predict"

# ===== FORM =====
with st.form("titanic_form"):
    p_class = st.selectbox("⚓ Class", [1, 2, 3])
    gender = st.selectbox("⚧ Gender", ["female", "male"])
    age = st.number_input("🎂 Age", 0, 100, 20)
    sib_sp = st.number_input("👨‍👩‍👧 Siblings/Spouses", 0)
    parch = st.number_input("👨‍👩‍👦 Parents/Children", 0)
    fare = st.number_input("💰 Fare", 0.0, 500.0, 10.0)
    embarked = st.selectbox("🚢 Port", ["C", "S", "Q"])

    submit = st.form_submit_button("🔮 Predict Fate")

# ===== REQUEST =====
if submit:
    data = {
        "p_class": p_class,
        "gender": gender,
        "age": age,
        "sib_sp": sib_sp,
        "parch": parch,
        "fare": fare,
        "embarked": embarked,
    }

    try:
        response = requests.post(api_url, json=data)

        if response.status_code == 200:
            result = response.json()["result"]

            if result == "alive":
                st.success("✨ The Oracle says: SURVIVAL ✨")
            else:
                st.error("💀 The Oracle says: DOOMED 💀")

        else:
            st.error("⚠️ API error")

    except:
        st.error("🌐 Connection failed to the dark API realm...")