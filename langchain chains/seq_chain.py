from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt1= PromptTemplate.from_template(
    "generate a detailed report on {topic}"
    )

prompt2=PromptTemplate.from_template(
    "summarize the following report in 5 bullet points: {report}"
)

model=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

parser=StrOutputParser()

chain=prompt1 | model |parser | prompt2 | model |parser

result=chain.invoke({'topic': 'crime rate in india'})

print(result)