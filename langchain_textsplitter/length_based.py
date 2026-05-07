from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter

loader=PyPDFLoader("Aptitude B.tech. VIth sem Booklet (2).pdf")

docs=loader.load()

splitter=CharacterTextSplitter(chunk_size=1000, chunk_overlap=0)
splits=splitter.split_documents(docs)

print(splits[0])