from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenRouter(model_name='openrouter/free')

parser= StrOutputParser()

template= PromptTemplate(
    template='Write 5 interesting facts about {topic}',
    input_variables=['topic']
)

chain= template | model | parser

result= chain.invoke({'topic':'Cricket'})

print(result)

chain.get_graph().print_ascii()