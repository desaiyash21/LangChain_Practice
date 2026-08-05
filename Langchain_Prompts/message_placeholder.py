from langchain_core.prompts import MessagesPlaceholder, ChatPromptTemplate

chat_history=[]

# chat template
chat_template= ChatPromptTemplate([
('system','You are a helpful customer support agent'),
MessagesPlaceholder(variable_name='chat_history'),
('human','{query}')
])

#load chat history
with open ('chat_history.txt') as f:
    chat_history.extend(f.readlines())



# Create prompt

prompt=chat_template.invoke({'chat_history':chat_history,'query':'Where is my refund?'})

print(prompt)



