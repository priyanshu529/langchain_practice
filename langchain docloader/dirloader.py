from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

loader=DirectoryLoader(
    path="sample folder",
    glob="**/*.pdf",
    loader_cls=PyPDFLoader
)

docs=loader.load()
print(docs[0].page_content)




docs=loader.lazy_load()
for doc in docs:
    print(doc.page_content)