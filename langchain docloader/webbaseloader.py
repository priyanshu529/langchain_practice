from langchain_community.document_loaders import WebBaseLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

model=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

prompt=ChatPromptTemplate.from_template("answer the following question from the \n {question} from the following text:\n{text}")

parser=StrOutputParser()

url="https://en.wikipedia.org/wiki/Artificial_intelligence"

loader=WebBaseLoader(url)
docs=loader.load()
chain=prompt|model|parser

print(chain.invoke({"question":"what is artificial intelligence?","text":docs[0].page_content}))