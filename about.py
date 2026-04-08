# about.py
import streamlit as st

def about_page():

    # Top card (rendered as HTML — unsafe_allow_html=True required)
    st.markdown(
        """
        <div style="
            background: linear-gradient(135deg, #0b1220, #111827);
            padding: 20px;
            border-radius: 12px;
            box-shadow: 0 6px 24px rgba(2,6,23,0.6);
            margin-bottom: 18px;">
            <h2 style="color:#7dd3fc; text-align:center; margin:0 0 6px 0;">ℹ️ About This App</h2>
            <p style="color:#cbd5e1; text-align:center; margin:0;">
                A simple tool to help farmers quickly check potato leaf & tuber issues and get practical recommendations.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Why useful
    st.markdown("### 🌟 Why This App Is Useful")
    st.markdown(
        """
        - Helps you **quickly find potato diseases** using a photo  
        - Gives **easy, practical treatment suggestions** farmers can follow  
        - Saves prediction history so you can track problems over time  
        - Works for leaf, tuber and live camera checks
        """
    )

    # How to use
    st.markdown("### 📸 How To Use (quick)")
    st.markdown(
        """
        1. Login or register (optional)  
        2. Choose **Leaf Detection** or **Tuber Detection** or **Live Camera**  
        3. Upload or capture a clear photo and click **Predict**  
        4. Read the result, view recommended steps, and save or download report
        """
    )

    # Benefits
    st.markdown("### 🌱 Benefits for Farmers")
    st.markdown(
        """
        - Quick decisions in the field  
        - Avoids unnecessary pesticide use  
        - Easy language and pictures for fast understanding  
        - Save time and reduce crop loss
        """
    )

    # Safety note
    st.markdown("### ⚠️ Safety Note")
    st.info(
        """
        This app provides guidance only. Always follow label instructions on pesticides and consult a local agronomist for major decisions.
        Wear protective gear when spraying.
        """
    )

    # FAQ (collapsible)
    with st.expander("❓ Frequently Asked Questions", expanded=False):
        st.markdown("**Q:** Is this a substitute for agronomist advice?\n\n**A:** No — it's a quick guide. For serious outbreaks consult an expert.")
        st.markdown("**Q:** Are chemical doses exact?\n\n**A:** Use doses as a guideline but always check product label and local regulations.")
        st.markdown("**Q:** How to get better photos?\n\n**A:** Good lighting, focus on the affected area, avoid heavy blur or shadows.")

    # Quick tips (cards)
    st.markdown("### 💡 Quick Field Tips")
    st.markdown(
        """
        - Take photos in daylight, avoid backlight  
        - Capture multiple leaves/tubers for a reliable result  
        - Do not handle tubers roughly before photographing (avoid bruises)  
        - Keep a notebook of dates and spray history
        """
    )

    # Contact / Feedback
    st.markdown("### ✉️ Contact & Feedback")
    st.markdown(
        """
        - If you find a bug or want a feature, please contact: **support@example.com**  
        - Add local extension office contact info here for real deployments.
        """
    )


