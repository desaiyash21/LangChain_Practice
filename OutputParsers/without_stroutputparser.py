from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenRouter(model_name='openai/gpt-oss-20b:free')

template1= PromptTemplate(
    template='Write a deatialed report on {topic}',
    input_variables=['topic']
)

template2= PromptTemplate(
    template='Write a summary for the following text. \n {text}',
    input_variables=['text']
)

prompt1= template1.invoke({'topic':'Black Hole'})

result= model.invoke(prompt1)
prompt2= template2.invoke({'text':result.content})

result1= model.invoke(prompt2)

print(result1.content)