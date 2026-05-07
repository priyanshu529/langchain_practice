from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from regex import template
import streamlit as st
from langchain_core.prompts import PromptTemplate,load_prompt
load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.9)
st.header('research tool')
paper_input=st.selectbox("select research paper", ("attention", "bert", "gpt"))
style_input=st.selectbox("select style", ("bullet points", "paragraph","technical","code-oriented"))

length_input=st.selectbox("select length", ("short(1-2 paragraphs)", "medium(3-4 paragraphs)", "long(5+ paragraphs)"))


template=load_prompt("template.json")


prompt=template.invoke({"paper": paper_input, "style": style_input, "length": length_input})

if st.button('Submit'):
    result=model.invoke(prompt)
    st.write(result.content)