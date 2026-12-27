import pandas as pd
import streamlit as st

from model import red_flags, train

st.set_page_config(page_title="Hinglish Scam Detector")


@st.cache_resource(show_spinner="Getting the detector ready...")
def get_model():
    return train()


try:
    model, scores = get_model()
except Exception as error:
    st.error("I couldn't load the training data. Check your internet connection and refresh the page.")
    st.caption(f"Details: {error}")
    st.stop()

st.title("Hinglish Scam Detector")
st.write("Got a message that feels off? Paste it here and press Check.")
text = st.text_area("SMS or WhatsApp message (English or Hinglish)")

if st.button("Check"):
    if not text.strip():
        st.warning("Paste a message first.")
    else:
        score = model.predict_proba([text])[0][1]
        if score >= 0.5:
            st.error(f"This message looks suspicious (model score: {score:.0%}).")
        else:
            st.success(f"No strong scam signal found (model score: {score:.0%}).")

        flags = red_flags(text)
        if flags:
            st.write("Things to check:")
            for flag in flags:
                st.write("⚠️", flag)
        st.caption("This is only a rough check. Don’t share an OTP or PIN.")

st.info("Please don’t paste messages with personal, banking, or account details.")

with st.expander("How it did on the sample data"):
    st.caption("These scores are from a small example set, not a measure of real-world accuracy.")
    st.table(pd.DataFrame(scores).T.style.format("{:.1%}"))
