import streamlit as st
import html
# ---------------------------- KNOWLEDGE BASE ----------------------------

agri_faq = {
    "early blight": """
### 🌿 Early Blight (Alternaria)
**Symptoms**
- Brown spots with yellow halos  
- Concentric ring patterns  
- Older leaves infected first  

**Control**
- Mancozeb → 2.5 g/L  
- Chlorothalonil → 2 g/L  
- Azoxystrobin → 0.5 ml/L  
- Spray every 7 days  
""",

    "late blight": """
### 🥀 Late Blight (Phytophthora) — Very Serious
**Symptoms**
- Water-soaked dark patches  
- White fungus layer under leaf  
- Rapid spread in cool & wet weather  

**Control**
- Ridomil Gold → 2.5 g/L  
- Cymoxanil + Mancozeb → 2 g/L  
- Spray every 5–7 days  
""",

    "dry rot": """
### 🟤 Dry Rot (Fusarium)
**Symptoms**
- Dry, hollow patches  
- Shriveled tubers  
- Brown internal decay  

**Control**
- Carbendazim → 1 g/L  
- Thiophanate-methyl → 2 g/L  
- Seed Treatment: Mancozeb → 3 g/kg  
""",

    "soft rot": """
### 🟡 Soft Rot (Bacterial)
**Symptoms**
- Watery, mushy decay  
- Bad odor  
- Fast rotting in warm & wet conditions  

**Control**
- Keep tubers dry  
- Dip in bleaching powder → 2 g/L  
- Improve storage ventilation  
""",

    "blackspot": """
### ⚫ Blackspot Disease (Tuber Bruising)
**NOT a fungal disease — it is a physical bruise**

**Symptoms**
- Black/grey patches inside tuber  
- Skin looks normal  
- No smell, no soft rot  
- Caused by pressure, dropping or rough handling  

**Causes**
- Mechanical injury  
- Dropping bags  
- Cold storage injury  
- Heavy stacked bags  

**Control / Prevention**
- Do NOT drop tubers from height  
- Handle gently during harvest  
- Storage: 12–15°C  
- Avoid stacking heavy bags  
- Maintain ventilation  

❗ No fungicide works — it is NOT an infection.
""",

    "fertilizer": """
### 🌱 Potato Fertilizer Schedule
- Basal Dose: 75:50:100 NPK kg/acre  
- Top-dressing Nitrogen at 30 & 45 days  
- Add potash for better tuber size  
""",

    "irrigation": """
### 💧 Irrigation Guide
- First irrigation: 7 days after planting  
- Cool climate: every 7–10 days  
- Hot climate: every 5 days  
""",

    "storage": """
### 🧊 Potato Storage Conditions
- Temperature: 12–15°C  
- Humidity: 85–90%  
- Dark, ventilated room  
- Do NOT expose to sunlight  
""",

    "healthy": """
### ✅ Healthy Potato Plant
- Normal green leaves  
- No spots  
- Follow regular fertilizer & irrigation schedule  
"""
}

# ---------------------------- RESPONSE FUNCTION ----------------------------

def get_reply(text):
    text = text.lower()
    for key in agri_faq:
        if key in text:
            return agri_faq[key]

    # Default fallback
    return """
### 🤖 I’m not fully sure about that.
Try asking about:
- Early blight  
- Late blight  
- Blackspot  
- Fertilizer  
- Irrigation  
- Storage  
"""

# ---------------------------- CHATBOT PAGE ----------------------------

def chatbot_page():

    # BEAUTIFUL UI CARD
    st.markdown("""
        <div style="
            background: linear-gradient(135deg, #1e293b, #0f172a);
            padding: 20px;
            border-radius: 14px;
            box-shadow: 0 4px 18px rgba(0,0,0,0.5);
            margin-bottom: 20px;">
            <h2 style="color:#7dd3fc; text-align:center;">
                🤖 Agriculture Chatbot
            </h2>
            <p style="color:#cbd5e1; text-align:center;">
                Ask anything about potato diseases, fertilizer, irrigation & storage
            </p>
        </div>
    """, unsafe_allow_html=True)

    # Initialize chat history
    if "chat_msgs" not in st.session_state:
        st.session_state.chat_msgs = []

    # ---------------- TEXT INPUT ----------------
    user_input = st.text_input("💬 Type your question:")

    if st.button("Send", use_container_width=True):
        if user_input.strip():
            reply = get_reply(user_input)
            st.session_state.chat_msgs.append(("You", user_input))
            st.session_state.chat_msgs.append(("Bot", reply))

    # ---------------- HISTORY ----------------
    st.markdown("<br><h4>📜 Chat History</h4>", unsafe_allow_html=True)


    for sender, msg in st.session_state.chat_msgs:
        safe_msg = html.escape(msg).replace("\n", "<br>")
        bg = "#1e293b" if sender == "You" else "#0f172a"

        st.markdown(
            f"""
            <div style="
                background:{bg};
                padding:12px;
                margin:8px 0;
                border-radius:12px;
                color:#e2e8f0;
                border:1px solid rgba(255,255,255,0.1);">
                <b style="color:#93c5fd;">{sender}:</b><br>{safe_msg}
            </div>
            """,
            unsafe_allow_html=True
        )
