import streamlit as st
from google import genai
from config import API_KEY

client=genai.Client(api_key=API_KEY)
    


st.set_page_config(
    page_title="GEN AI CHATBOT",
    page_icon="❤️‍🩹",
    layout="wide"
)

st.header("THIS A AI POWERD GEN AI CHATBOT")
st.subheader("HERE WE USE GEMINI API SERVICE")
st.write("CHAT WITH THE AI BOT")

prompt=st.text_area("ENTER YOUR QUESTION")

if st.button("GENERATE ANSWER"):
    if prompt=="":
        st.warning("PLEASE ENTER A QUESTION")
    else:
        response=client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt
        )

        st.subheader("AI BOT RESPONSE")
        st.success(response.text)