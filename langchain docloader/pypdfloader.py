# pypdf loader is a document loader in langchain used to load cintent from pdf files and convert each page into a document object 
from langchain_community.document_loaders import PyPDFLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

model=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)


loader=PyPDFLoader("Aptitude B.tech. VIth sem Booklet.pdf")

documents=loader.load()

print(documents[0].page_content)