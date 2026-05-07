from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv

load_dotenv()

model=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

prompt=ChatPromptTemplate.from_template("write a summary of the paragraph below:\n\n{input_text}")

parser=StrOutputParser()

loader=TextLoader("random.txt",encoding="utf-8")

documents=loader.load()
#type of documents is list of langchain Document


chain=prompt|model|parser

result=chain.invoke(documents[0].page_content)
#documents[0].page_content is the text content of the first document in the list, which is passed to the chain for processing.
print(result)