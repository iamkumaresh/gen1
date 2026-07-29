import streamlit as st
from google import genai

# Configure page config first before rendering any UI elements
st.set_page_config(
    page_title="GEN AI CHATBOT",
    page_icon="❤️‍🩹",
    layout="wide"
)

# Fetch API key safely from Streamlit Secrets
api_key = st.secrets.get("GEMINI_API_KEY")

if not api_key:
    st.error("Missing GEMINI_API_KEY. Please add it to your Streamlit App Secrets.")
    st.stop()

# Initialize Client
client = genai.Client(api_key=api_key)

st.header("THIS IS AN AI-POWERED GEN AI CHATBOT")
st.subheader("HERE WE USE GEMINI API SERVICE")
st.write("CHAT WITH THE AI BOT")

prompt = st.text_area("ENTER YOUR QUESTION")

if st.button("GENERATE ANSWER"):
    if not prompt.strip():
        st.warning("PLEASE ENTER A QUESTION")
    else:
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            st.subheader("AI BOT RESPONSE")
            st.success(response.text)
        except Exception as e:
            st.error(f"Error generating response: {e}")