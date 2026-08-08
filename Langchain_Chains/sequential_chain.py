from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenRouter(model_name='openrouter/free')

parser = StrOutputParser()

template1= PromptTemplate(
    template='Write a detailed report on {topic}',
    input_variables=['topic']
)

template2 = PromptTemplate(
    template='Write 5 lines summary on following text. \n {text}',
    input_variables=['text']
)

chain= template1 | model | parser | template2 | model | parser

result= chain.invoke({'topic':'Unemployment in India'})

print(result)

chain.get_graph().print_ascii()