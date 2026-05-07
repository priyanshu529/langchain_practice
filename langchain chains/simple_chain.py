from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()

prompt = PromptTemplate.from_template(
    "generate 5 interesting facts about {topic}"
                                      )

model=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

parser=StrOutputParser()

chain = prompt | model | parser

result=chain.invoke({'topic': 'space exploration'})

print(result)