from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


load_dotenv()

model=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.9,max_tokens=150)
#system message sets the behavior of the assistant,
# human message is the user input and ai message is the response from the model. 
# we can also have multiple human and ai messages to create a conversation history which helps in maintaining context and coherence in the conversation.
messages=[
    SystemMessage(content="You are a helpful assistant that provides concise and accurate information."),
    HumanMessage(content="tell me about langchain")
]
result=model.invoke(messages)

messages.append(AIMessage(content=result.content))

print(result.content)
