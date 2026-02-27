import streamlit as st
from model import predict_spam
from agent import explain_prediction

st.set_page_config(page_title="AI Spam Detection Agent")

st.title("📧 AI Spam Detection Agent")

message = st.text_area("Enter Email Message")

if st.button("Detect Spam"):
    if message.strip() == "":
        st.warning("Please enter a message")
    else:
        prediction = predict_spam(message)

        if prediction == "spam":
            st.error("🚨 This is SPAM")
        else:
            st.success("✅ This is NOT SPAM")

        explanation = explain_prediction(message, prediction)
        st.info(explanation)