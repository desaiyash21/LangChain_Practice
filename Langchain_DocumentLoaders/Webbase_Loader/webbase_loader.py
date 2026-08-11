from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.document_loaders import WebBaseLoader
from dotenv import load_dotenv


load_dotenv()

model= ChatOpenRouter(model_name='openrouter/free')

parser= StrOutputParser()

prompt= PromptTemplate(
    template='Answer the question {question} from the given text \n {text}',
    input_variables=['question','text']
)

url='https://www.amazon.in/dp/B0DSKL9MQ8?pd_rd_w=Oyp1S&content-id=amzn1.sym.b1839342-d3b9-4aae-b70e-1197f5cb397a&pf_rd_p=b1839342-d3b9-4aae-b70e-1197f5cb397a&pf_rd_r=4HGD0NV2AH64QVYCD4NF&pd_rd_wg=Op1C8&pd_rd_r=8c365e53-2e18-46be-a721-606cb5451b35&th=1'

loader= WebBaseLoader(url)

docs= loader.load()

chain= prompt | model | parser

result= chain.invoke({'question':'Give Device specifications for this product','text':docs[0].page_content})

print(result)
