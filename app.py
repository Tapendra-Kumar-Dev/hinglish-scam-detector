import pandas as pd
import streamlit as st

from model import red_flags, train

st.set_page_config(page_title="Hinglish Scam Detector")


@st.cache_resource(show_spinner="Training the model...")
def get_model():
    return train()


try:
    model, scores = get_model()
except Exception as error:
    st.error("The detector could not load its training data. Check your internet connection and refresh the page.")
    st.caption(f"Details: {error}")
    st.stop()

st.title("Hinglish Scam Detector")
st.write("Check a message for scam signals in English or Hinglish. The result is an estimate, not a guarantee.")
text = st.text_area("Paste an SMS or WhatsApp message (English or Hinglish)")

if st.button("Check"):
    if not text.strip():
        st.warning("Enter a message first.")
    else:
        score = model.predict_proba([text])[0][1]
        show = st.error if score >= 0.5 else st.success
        show(f"{'Likely scam' if score >= 0.5 else 'No scam detected'} (scam score {score:.0%})")
        for flag in red_flags(text):
            st.write("⚠️", flag)
        st.caption("This can be wrong. Never share an OTP or PIN.")

st.info("Avoid pasting real messages that contain personal, financial, or account information.")

with st.expander("Test results"):
    st.table(pd.DataFrame(scores).T.style.format("{:.1%}"))
