from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


load_dotenv()

llm= HuggingFaceEndpoint(
    repo_id='Qwen/Qwen2.5-Coder-7B-Instruct',
    task='text-generation'
)

model= ChatHuggingFace(llm=llm)

message= [SystemMessage(content='You are a helpful assistant'),
          HumanMessage(content='Tell me about Langchain')]

result= model.invoke(message)

message.append(AIMessage(content=result.content))

print(message)