from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenRouter(model_name='openrouter/free')

template1= PromptTemplate(
    template='Write a detailed report on the topic {topic}',
    input_variables=['topic']
)

template2= PromptTemplate(
    template='Write a 5 line summary for the following text. \n {text}',
    input_variables=['text']
)

parser= StrOutputParser()

chain= template1 | model | parser | template2 | model | parser 

result= chain.invoke({'topic':'Black Hole'})

print(result)