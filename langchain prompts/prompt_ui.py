from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from regex import template
import streamlit as st
from langchain_core.prompts import PromptTemplate
load_dotenv()
model=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.9)
st.header('research tool')
paper_input=st.selectbox("select research paper", ("attention", "bert", "gpt"))
style_input=st.selectbox("select style", ("bullet points", "paragraph","technical","code-oriented"))

length_input=st.selectbox("select length", ("short(1-2 paragraphs)", "medium(3-4 paragraphs)", "long(5+ paragraphs)"))

#can also use f string instead of prompt template but prompt template is more efficient and easier to read and maintain
template = PromptTemplate(
    template="""
You are an expert research analyst.

Task: Summarize the following research paper with high accuracy and clarity.

INPUT PAPER:
{paper}

INSTRUCTIONS:
- Style: {style}
- Length: {length}
- Maintain factual correctness (do NOT hallucinate)
- If information is missing, explicitly state "Not specified in the paper"

OUTPUT FORMAT:

1. Title:
2. Core Idea (2-3 sentences):
3. Problem Statement:
4. Methodology:
5. Key Findings / Results:
6. Contributions:
7. Limitations:
8. Real-world Applications:
9. Simple Explanation (ELI5):

Ensure the summary is structured, concise, and easy to read.
""",
    input_variables=["paper", "style", "length"],
    validate_template=True
)
prompt=template.invoke({"paper": paper_input, "style": style_input, "length": length_input})

if st.button('Submit'):
    result=model.invoke(prompt)
    st.write(result.content)