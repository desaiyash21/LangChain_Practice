from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()


llm=HuggingFaceEndpoint(
    repo_id='Qwen/Qwen2.5-Coder-7B-Instruct',
    task='text-generation'
)
model= ChatHuggingFace(llm=llm)

chatHistory= [SystemMessage(content='You are a helpful AI assitant')]

while True:
    user_input= input('You: ')
    chatHistory.append(HumanMessage(content=user_input))
    if user_input == 'exit':
        break
    result= model.invoke(user_input)
    chatHistory.append(AIMessage(content=result.content))
    print('AI: ',result.content)

print(chatHistory)

