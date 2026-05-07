from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-pro",   # or gemini-1.5-flash
    temperature=0.7
)

response = llm.invoke("What is the capital of France?")
print(response.content)