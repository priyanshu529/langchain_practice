from langchain_core.prompts import ChatPromptTemplate
#used for multi-turn conversations where we have a conversation history and we want to maintain the context of the conversation.
chat_template=ChatPromptTemplate([('system','you are a helpful {domain} expert'),('human','explain in simple terms what is {topic}')])

prompt=chat_template.invoke({'domain':'math','topic':'calculus'})
print(prompt)