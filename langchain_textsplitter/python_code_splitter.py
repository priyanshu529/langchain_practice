from langchain_text_splitters import RecursiveCharacterTextSplitter,Language


code='''
class PDFProcessor:
    def __init__(self, file_path, chunk_size=1000, chunk_overlap=100):
        self.file_path = file_path
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.documents = None
        self.splits = None



if __name__ == "__main__":
    file_path = "Aptitude B.tech. VIth sem Booklet (2).pdf"

    processor = PDFProcessor(file_path)

    processor.load_pdf()
    processor.split_text()
    processor.display_chunks()
'''

splitter=RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=300,
    chunk_overlap=0
)
chunks= splitter.split_text(code)
print(chunks[0])