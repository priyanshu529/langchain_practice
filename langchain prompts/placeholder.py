from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder

#chat template
chat_template=ChatPromptTemplate([('system','you are a helpful customer support agent'),('human','{query}'),MessagesPlaceholder(variable_name="chat_history")])

#load chat history 
chat_history=[]
with open("chat_history.txt") as f:
    chat_history.extend(f.readlines())

#create prompt
prompt=chat_template.invoke({'chat_history': chat_history, 'query': "what is the status of my order?"})
print(prompt)