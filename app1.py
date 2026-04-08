# app.py - Potato Disease Detection (UI-enhanced)
import streamlit as st
from streamlit.components.v1 import html
import sqlite3
import hashlib
import numpy as np
import os
import tensorflow as tf

from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from datetime import datetime
from streamlit_option_menu import option_menu





# ------------------------- PAGE CONFIG ---------------------------
st.set_page_config(page_title="Potato Disease Detection", page_icon="🥔", layout="centered", initial_sidebar_state="expanded")
from chatbot import chatbot_page
from about import about_page


# ------------------------- SAFE CSS + HEADER ---------------------------
def load_css():
    # Modern dark theme + cards + buttons
    html(
        """
        <style>
            /* Global background and font */
            :root{
                --bg:#0f1720;
                --card:#0b1220;
                --muted:#9aa4b2;
                --accent:#ffb86b;
                --accent-2:#7bd389;
                --glass: rgba(255,255,255,0.03);
            }
            .stApp, .main {
                background: linear-gradient(180deg, var(--bg) 0%, #0b1220 100%);
                color: #e6eef6;
                font-family: "Inter", "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
            }

            /* Header */
            .header {
                display:flex;
                align-items:center;
                justify-content:space-between;
                gap:20px;
                padding:16px 12px 6px 12px;
                margin-bottom:8px;
            }
            .title-block {
                display:flex;
                align-items:center;
                gap:14px;
            }
            .logo {
                width:64px;
                height:64px;
                background: radial-gradient(circle at 30% 20%, #ffd39a 0%, #ffb86b 35%, #ff8a4c 100%);
                border-radius:14px;
                display:flex;
                align-items:center;
                justify-content:center;
                font-weight:800;
                color:#1b1b1b;
                font-size:28px;
                box-shadow: 0 6px 20px rgba(0,0,0,0.6);
            }
            .app-title { font-size:22px; margin:0; font-weight:700; }
            .app-sub { color:var(--muted); margin:0; font-size:13px; margin-top:2px; }

            /* Card */
            .card {
                background: linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
                border: 1px solid rgba(255,255,255,0.03);
                padding:20px;
                border-radius:14px;
                box-shadow: 0 8px 30px rgba(2,6,23,0.6);
            }

            /* Upload area */
            .uploader {
                border: 1px dashed rgba(255,255,255,0.06);
                padding:14px;
                border-radius:10px;
                text-align:center;
                color:var(--muted);
            }

            /* Predict card */
            .predict-card {
                background: linear-gradient(90deg, rgba(14,18,26,0.5), rgba(7,10,14,0.5));
                border-radius:12px;
                padding:14px;
                margin-top:12px;
                border:1px solid rgba(255,255,255,0.03);
            }
            .predict-label { font-size:18px; font-weight:700; margin-bottom:6px; }
            .predict-sub { color:var(--muted); font-size:13px; margin-bottom:12px; }

            /* History */
            .history-item {
                display:flex;
                gap:12px;
                align-items:center;
                background:var(--glass);
                padding:10px;
                border-radius:12px;
                border:1px solid rgba(255,255,255,0.02);
            }
            .history-thumb { width:120px; height:80px; object-fit:cover; border-radius:8px; }

            /* Buttons */
            .stButton>button {
                border-radius:10px;
                padding:8px 14px;
            }

            /* Sidebar tweaks */
            .css-1d391kg { padding-top: 6px; } /* reduce default */
            .footer { color:var(--muted); font-size:12px; margin-top:18px; text-align:center; }

            /* small screens */
            @media (max-width:600px) {
                .logo { width:48px; height:48px; font-size:22px; }
                .app-title { font-size:18px; }
            }
            .metric-card {
                padding:20px;
                border-radius:14px;
                color:white;
                text-align:center;
                box-shadow:0 4px 20px rgba(0,0,0,0.4);
                margin-bottom:12px;
                border:1px solid rgba(255,255,255,0.1);
            }
            .metric-green {
                background:linear-gradient(135deg,#4ade80,#16a34a);
            }
            .metric-blue {
                background:linear-gradient(135deg,#60a5fa,#2563eb);
            }
            .metric-orange {
                background:linear-gradient(135deg,#fb923c,#ea580c);
            }
            .metric-title {
                font-size:14px;
                opacity:0.85;
            }
            .metric-value {
                font-size:26px;
                font-weight:700;
                margin-top:4px;
            }



        
          
        </style>

        <div class="header">
            <div class="title-block">
                <div class="logo">🥔</div>
                <div>
                    <div class="app-title">Potato Disease Detection</div>
                    <div class="app-sub">Leaf & tuber disease detection • quick recommendations</div>
                </div>
            </div>
            <div style="text-align:right">
                <div style="font-size:12px;color: rgba(255,255,255,0.6)">Built for growers & students</div>
                <div style="font-size:12px;color: rgba(255,255,255,0.35)">Model: ResNet / Custom</div>
            </div>
        </div>
        """,
        height=0,
    )

# call once
load_css()

st.markdown("""
<style>
.metric-card {
    width: 100%;
    background: linear-gradient(135deg, #4ade80, #16a34a);
    padding: 18px;
    border-radius: 14px;
    text-align: center;
    color: white;
    box-shadow: 0 4px 20px rgba(0,0,0,0.4);
    margin-bottom: 16px;
    border: 1px solid rgba(255,255,255,0.15);
    display: block !important;
}

.metric-blue {
    background: linear-gradient(135deg, #60a5fa, #2563eb);
}

.metric-orange {
    background: linear-gradient(135deg, #fb923c, #ea580c);
}

.metric-title {
    font-size: 14px;
    opacity: 0.9;
}

.metric-value {
    font-size: 26px;
    margin-top: 4px;
    font-weight: 700;
}
</style>
""", unsafe_allow_html=True)





# ------------------------- DATABASE SETUP ---------------------------
def init_db():
    conn = sqlite3.connect('potato_app.db')
    c = conn.cursor()

    # USER TABLE
    c.execute('''CREATE TABLE IF NOT EXISTS users(
                    username TEXT PRIMARY KEY,
                    password TEXT
                )''')

    # HISTORY TABLE (UPDATED)
    c.execute('''CREATE TABLE IF NOT EXISTS history(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT,
                    type TEXT,
                    result TEXT,
                    image_path TEXT,
                    timestamp TEXT
                )''')

    # If DB was created earlier without image_path, ensure column exists
    try:
        c.execute("PRAGMA table_info(history)")
        cols = [r[1] for r in c.fetchall()]
        if "image_path" not in cols:
            c.execute("ALTER TABLE history ADD COLUMN image_path TEXT")
    except Exception:
        pass

    conn.commit()
    conn.close()

init_db()

# ------------------------- HELPERS ---------------------------
def make_hash(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def save_uploaded_image(uploaded_file, username):
    folder = "user_images"
    if not os.path.exists(folder):
        os.makedirs(folder)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    # keep extension if provided
    _, ext = os.path.splitext(uploaded_file.name) if hasattr(uploaded_file, "name") else ("", ".jpg")
    ext = ext if ext else ".jpg"
    filename = f"{username}_{timestamp}{ext}"
    filepath = os.path.join(folder, filename)

    with open(filepath, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return filepath

def preprocess(img_file):
    # img_file can be a file-like object from st.file_uploader
    img = image.load_img(img_file, target_size=(224, 224))
    arr = image.img_to_array(img)
    arr = np.expand_dims(arr, axis=0)
    arr = arr / 255.0
    return arr

def preprocess_tuber(img_file):
    img = image.load_img(img_file, target_size=(300, 300))
    img_array = image.img_to_array(img)
    img_array = tf.keras.applications.efficientnet.preprocess_input(img_array)
    img_array = np.expand_dims(img_array, axis=0)
    return img_array



def get_recommendation(label):
    rec = {
        "healthy": """
## ✅ Plant is Healthy

Your plant/tuber shows **no visible diseases**.

### 🌱 Recommended Practices
- Continue **regular irrigation** (avoid over-watering).
- Apply **NPK 10:26:26** at 45 days for balanced growth.
- Maintain **good soil drainage**.
- Monitor plants weekly for **early symptoms**.
- Remove weeds to improve airflow.

### 🛡️ Preventive Measures
- Spray **Neem Oil (2–3%)** every 15 days as a natural preventive.
- Maintain **field hygiene** and remove plant debris.
""",

        "early": """
## 🌿 Early Blight (Alternaria solani)

### 🔹 Recommended Fungicides
- **Mancozeb 75% WP** → *2.5 g per liter*
- **Chlorothalonil 75% WP** → *2 g per liter*
- **Azoxystrobin 250 SC** → *0.5 ml per liter*

### 🔁 Spray Schedule
1. **Spray immediately** after symptoms appear  
2. **Second spray** after *7 days*  
3. **Third spray** if symptoms persist  

### 🌾 Organic Alternatives
- Neem oil (2–3%) spray  
- Copper oxychloride (0.3%)  

### 🧑‍🌾 Cultural & Field Practices
- Remove **infected leaves**  
- Increase **spacing/ventilation**  
- Avoid overhead watering  
- Use **resistant varieties**  

### ⚠️ Safety Notes
- Always wear gloves & mask while spraying.
- Do not mix fungicides unless label recommends.
""",

        "late": """
## 🥀 Late Blight (Phytophthora infestans) — **Highly Damaging**

This disease spreads **very fast**, especially in cool & moist weather.

### 🔹 Immediate Fungicide (Systemic)
- **Metalaxyl + Mancozeb (Ridomil Gold / MZ)**  
  → *2.5 g per liter*

### 🔹 Follow-up Fungicides (Contact + Curative)
- **Cymoxanil + Mancozeb** → *2 g per liter*
- **Dimethomorph + Mancozeb** → *2 g per liter*

### 🔁 Spray Schedule
- Repeat **every 5–7 days** during active infection.
- Alternate fungicides to prevent **resistance**.

### 🌾 Field Management
- Improve **drainage**, avoid leaf wetness.
- Remove **infected plants** immediately.
- Do not allow water to stagnate in field.

### 🌱 Organic Preventive Option
- Copper hydroxide / Copper oxychloride (0.3%)
""",

        "blackspot": """
## ⚫ Black Spot (Tuber Disease)

Mostly appears during storage or post-harvest handling.

### 🔹 Treatment Before Storage
- **Thiophanate-methyl** → *2 g per liter*
- **Carbendazim 50% WP** → *1 g per liter*

Dip tubers briefly, then dry in shade before storage.

### 🧊 Storage Recommendations
- Maintain **12–15°C** storage temperature.
- Avoid **bruising** and rough handling.
- Keep store **well-ventilated** and dry.

### 🛡️ Prevention
- Use clean crates.
- Sort out damaged tubers before storage.
""",

        "dry_rot": """
## 🟤 Dry Rot (Fusarium spp.)

Common during storage and seed cutting.

### 🔹 Fungicide Treatment
- **Thiophanate-methyl** → *2 g per liter*
- **Carbendazim (Bavistin)** → *1 g per liter*

### 🥔 Seed Tuber Treatment
- Treat seed tubers with **Mancozeb 75% WP**  
  → *3 g per kg of tubers*

### 🧊 Storage Care
- Ensure **proper ventilation**.
- Use **disease-free seed material**.
- Store only **fully cured** tubers.
""",

        "soft_rot": """
## 🟡 Soft Rot (Bacterial Disease)

Soft, watery, foul-smelling rot caused by bacteria.

### 🧴 Immediate Control
- Dip or wash tubers in **bleaching powder solution**  
  → *2 g per liter*  
- Dry well before storage.

### 🧊 Storage Management
- Maintain **15–20°C** with good ventilation.
- Avoid **waterlogging**.
- Handle tubers gently to prevent wounds.

### 🛡️ Prevention
- Use clean tools for cutting.
- Remove infected tubers immediately.
""",
    }

    return rec.get(label.lower(), "⚠️ No recommendation available for this disease.")


# small utility to show formatted time
def format_ts(ts_str):
    try:
        dt = datetime.fromisoformat(ts_str)
    except Exception:
        try:
            dt = datetime.fromisoformat(ts_str.split(".")[0])
        except Exception:
            try:
                dt = datetime.strptime(ts_str, "%Y-%m-%d %H:%M:%S.%f")
            except Exception:
                return ts_str
    return dt.strftime("%b %d, %Y • %I:%M %p")

# --------------------------- UI COMPONENTS ------------------------------
def register_page():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("Create Account")
    st.write("Create a free account to save your prediction history.")
    col1, col2 = st.columns([2, 1])
    with col1:
        username = st.text_input("Username", key="reg_username", placeholder="Enter username")
    with col2:
        pass
    password = st.text_input("Password", key="reg_password", type="password", placeholder="At least 4 characters")
    confirm = st.text_input("Confirm Password", key="reg_confirm", type="password", placeholder="Re-enter password")

    if st.button("Create Account", key="create_account", use_container_width=True):
        if username.strip() == "":
            st.error("Username cannot be empty")
        elif len(password) < 4:
            st.error("Password must be at least 4 characters")
        elif password != confirm:
            st.error("Passwords do not match!")
        else:
            conn = sqlite3.connect("potato_app.db")
            c = conn.cursor()
            c.execute("SELECT * FROM users WHERE username=?", (username,))
            if c.fetchone():
                st.error("Username already exists!")
            else:
                c.execute("INSERT INTO users(username, password) VALUES (?, ?)", (username, make_hash(password)))
                conn.commit()
                st.success("🎉 Account created successfully! Please login.")
                st.balloons()
            conn.close()

    st.markdown("</div>", unsafe_allow_html=True)

def login_page():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("Welcome Back")
    st.write("Sign in to access your saved predictions and settings.")

    username = st.text_input("Username", key="login_username", placeholder="Enter username")
    password = st.text_input("Password", key="login_password", type="password", placeholder="Enter password")

    if st.button("Login", key="login_btn", use_container_width=True):
        conn = sqlite3.connect("potato_app.db")
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, make_hash(password)))
        user = c.fetchone()
        conn.close()

        if user:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success("🎉 Login Successful!")
            st.rerun()

            

        else:
            st.error("Incorrect username or password")

    st.markdown("</div>", unsafe_allow_html=True)


def history_page():
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("Your Prediction History")

    try:
        conn = sqlite3.connect('potato_app.db')
        c = conn.cursor()
        c.execute("SELECT type, result, image_path, timestamp FROM history WHERE username=? ORDER BY id DESC",
                  (st.session_state.username,))
        rows = c.fetchall()
        conn.close()
    except Exception as e:
        st.error(f"Database error: {e}")
        rows = []

    if rows:
        for r in rows:
            col1, col2 = st.columns([1, 3])
            with col1:
                if r[2] and os.path.exists(r[2]):
                    st.image(r[2], width=160)
                else:
                    st.write("Image missing")

            with col2:
                st.markdown(f"**Type:** {r[0]}")
                st.markdown(f"**Result:** {r[1].title()}")
                st.markdown(f"**Time:** {format_ts(r[3])}")

                with st.expander("Recommendation"):
                    st.markdown(get_recommendation(r[1]))

            st.markdown("---")
    else:
        st.info("No history found.")

    st.markdown("</div>", unsafe_allow_html=True)


def home_page():
    st.markdown("## 🌈 Quick Tools")

    col_a, col_b, col_c = st.columns(3)

    with col_a:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">Saved Predictions</div>
            <div class="metric-value">{get_prediction_count(st.session_state.username)}</div>
        </div>
        """, unsafe_allow_html=True)

    with col_b:
        st.markdown(f"""
        <div class="metric-card metric-blue">
            <div class="metric-title">Models</div>
            <div class="metric-value">Leaf + Tuber</div>
        </div>
        """, unsafe_allow_html=True)

    with col_c:
        st.markdown(f"""
        <div class="metric-card metric-orange">
            <div class="metric-title">Last Login</div>
            <div class="metric-value">{datetime.now().strftime("%b %d, %Y")}</div>
        </div>
        """, unsafe_allow_html=True)

   # tab1, tab2, tab3 = st.tabs(["🌿 Leaf Detection", "🟤 Tuber Detection", "📷 Live Camera"])
    selected = option_menu(menu_title=None, options=["Leaf Detection", "Tuber Detection", "Live Camera"], icons=["leaf", "circle-square", "camera"], default_index=0, orientation="horizontal", key="main_tabs")
    # ---------------- LEAF TAB ----------------
    if selected == "Leaf Detection":
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("Leaf Detection")
        st.write("Upload a clear image of the leaf (top view preferred).")
        col1, col2 = st.columns([2,1])
        with col1:
            leaf_img = st.file_uploader("Choose Leaf Image", type=["jpg", "png", "jpeg"], key="leaf_uploader", help="Drag and drop or click to browse")
        with col2:
            st.write("Tips")
            st.write("- Ensure good lighting")
            st.write("- Avoid heavy blur")
            st.write("- Capture several leaves if possible")

        if leaf_img:
            st.image(leaf_img, width=360, caption="Uploaded image preview")
            if st.button("Predict Leaf Disease", key="leaf_predict", use_container_width=True):
                with st.spinner("Running prediction..."):
                    try:
                        model = load_model("potato_leaf_model.h5")
                        arr = preprocess(leaf_img)
                        pred = model.predict(arr)
                        leaf_classes = ["early", "late", "healthy"]
                        label = leaf_classes[int(np.argmax(pred))]
                        rec = get_recommendation(label)

                        image_path = save_uploaded_image(leaf_img, st.session_state.username)
                        conn = sqlite3.connect('potato_app.db')
                        c = conn.cursor()
                        c.execute("INSERT INTO history(username, type, result, image_path, timestamp) VALUES (?, ?, ?, ?, ?)",
                                  (st.session_state.username, "Leaf", label, image_path, datetime.now().isoformat()))
                        conn.commit()
                        conn.close()

                        st.markdown(f"<div class='predict-card'><div class='predict-label'>Prediction: {label.title()}</div><div>{rec}</div></div>", unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"Error during prediction: {e}")
        else:
            st.markdown('<div class="uploader">No image selected — upload a leaf image to start</div>', unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    # ---------------- TUBER TAB ----------------
    if selected == "Tuber Detection":
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("Tuber Detection")
        st.write("Upload a tuber image (cross-section or surface) for storage / rot checks.")
        col1, col2 = st.columns([2,1])
        with col1:
            tuber_img = st.file_uploader("Choose Tuber Image", type=["jpg", "png", "jpeg"], key="tuber_uploader", help="Drag and drop or click to browse")
        with col2:
            st.write("Tips")
            st.write("- Photo of cut tuber helps with internal rot")
            st.write("- Avoid extreme darkness")

        if tuber_img:
            st.image(tuber_img, width=360, caption="Uploaded image preview")
            if st.button("Predict Tuber Disease", key="tuber_predict", use_container_width=True):
                with st.spinner("Running prediction..."):
                    try:
                        model = load_model("final_model_B3.keras")
                        arr = preprocess_tuber(tuber_img)
                        pred = model.predict(arr)
                        tuber_classes = ["blackspot", "healthy", "dry_rot", "soft_rot"]


                        label = tuber_classes[int(np.argmax(pred))]
                        rec = get_recommendation(label)

                        image_path = save_uploaded_image(tuber_img, st.session_state.username)
                        conn = sqlite3.connect('potato_app.db')
                        c = conn.cursor()
                        c.execute("INSERT INTO history(username, type, result, image_path, timestamp) VALUES (?, ?, ?, ?, ?)",
                                  (st.session_state.username, "Tuber", label, image_path, datetime.now().isoformat()))
                        conn.commit()
                        conn.close()

                        st.markdown(f"<div class='predict-card'><div class='predict-label'>Prediction: {label.title()}</div><div>{rec}</div></div>", unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"Error during prediction: {e}")
        else:
            st.markdown('<div class="uploader">No image selected — upload a tuber image to start</div>', unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)

    # ---------------- HISTORY TAB ----------------
# ---------------- CAMERA TAB ----------------
    if selected == "Live Camera":
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.subheader("Live Camera Capture")

        camera_img = st.camera_input("Capture Image", key="camera_capture")

        if camera_img is not None:
            st.image(camera_img, caption="Captured Image Preview", width=360)

            if st.button("Predict From Camera", use_container_width=True):
                with st.spinner("Running prediction..."):
                    try:
                        model = load_model("potato_leaf_model.h5")  # default model for camera
                        arr = preprocess(camera_img)
                        pred = model.predict(arr)
                        leaf_classes = ["early", "late", "healthy"]
                        label = leaf_classes[int(np.argmax(pred))]
                        rec = get_recommendation(label)

                        # Save image
                        image_path = save_uploaded_image(camera_img, st.session_state.username)

                        conn = sqlite3.connect('potato_app.db')
                        c = conn.cursor()
                        c.execute("INSERT INTO history(username, type, result, image_path, timestamp) VALUES (?, ?, ?, ?, ?)",
                                (st.session_state.username, "Camera", label, image_path, datetime.now().isoformat()))
                        conn.commit()
                        conn.close()

                        st.markdown(
                            f"<div class='predict-card'><div class='predict-label'>Prediction: {label.title()}</div>"
                            f"<div class='predict-sub'>Confidence: {np.max(pred):.2f}</div><div>{rec}</div></div>",
                            unsafe_allow_html=True
                        )

                    except Exception as e:
                        st.error("Error during camera prediction: ")

        st.markdown("</div>", unsafe_allow_html=True)

# --------------------------- MAIN LOGIC ------------------------------
# initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""

# helper: quick count of predictions
def get_prediction_count(username):
    try:
        conn = sqlite3.connect('potato_app.db')
        c = conn.cursor()
        c.execute("SELECT COUNT(*) FROM history WHERE username=?", (username,))
        n = c.fetchone()[0]
        conn.close()
        return n
    except Exception:
        return "—"

# Sidebar
# Sidebar
st.sidebar.title("Account")
if st.session_state.logged_in:
    st.sidebar.success(f"Logged in as\n*{st.session_state.username}*")
    st.sidebar.write("")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

    st.sidebar.markdown("*Quick Links*")

    if st.sidebar.button("Go to Home"):
        st.session_state.page = "home"
        st.rerun()

    if st.sidebar.button("📜 View History"):
        st.session_state.page = "history"
        st.rerun()
    if st.sidebar.button("🤖 Chatbot"):
        st.session_state.page = "chatbot"
        st.rerun()
    if st.sidebar.button("ℹ️ About"):
        st.session_state.page = "about"
        st.rerun()
    
    



    # ---------------- PAGE ROUTER ----------------
    if "page" not in st.session_state:
        st.session_state.page = "home"

    if st.session_state.page == "home":
        home_page()

    elif st.session_state.page == "history":
        history_page()
    elif st.session_state.page == "chatbot":
        chatbot_page()
    elif st.session_state.page == "about":
        about_page()
    
    

else:
    with st.sidebar:
        choice = option_menu(menu_title="Menu", options=["Login", "Register"])
    st.sidebar.markdown("---")
    st.sidebar.markdown("Need an account? Register to save results.")
    if choice == "Login":
        login_page()
    else:
        register_page()
