from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-2.5-flash')

#1st prompt for llm ->detailed report
template1=ChatPromptTemplate.from_template(
    'write a detailed report about {topic}'
)

#2nd prompt for llm ->summary of the report
template2=ChatPromptTemplate.from_template(
    'write a 5 line summary of the following report: {report}'
)

parser=StrOutputParser()

prompt1=template1.invoke({'topic':"black hole"})
report=model.invoke(prompt1)
report_str=parser.parse(report)


prompt2=template2.invoke({'report':report_str})
summary=model.invoke(prompt2)
summary_str=parser.parse(summary)

print(summary_str)