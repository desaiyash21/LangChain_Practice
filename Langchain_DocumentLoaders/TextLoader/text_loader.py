from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import TextLoader 
from dotenv import load_dotenv


load_dotenv()

model= ChatOpenRouter(model_name='openrouter/free')

parser= StrOutputParser()

loader= TextLoader('cricket.txt',encoding='utf-8')

docs=loader.load()

prompt= PromptTemplate(
    template='Write a summary of the below poem \n {poem}',
    input_variables=['poem']
)

chain= prompt | model | parser

result= chain.invoke({'poem':docs[0].page_content})

print(result)