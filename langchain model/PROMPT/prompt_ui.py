from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
load_dotenv()

st.header('research tool')
user_input=st.text_input('enter your query')

if st.button('Submit'):
    st.text('Generating response...')