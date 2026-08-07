from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenRouter(model_name='openrouter/free')

schema= [
    ResponseSchema(name='fact_1', description='Fact 1 about the topic'),
    ResponseSchema(name='fact_2', description='Fact 2 about the topic'),
    ResponseSchema(name='fact_3', description='Fact 3 about the topic')
]

parser= StructuredOutputParser.from_response_schemas(schema)

template= PromptTemplate(
    template='Give 3 facts about {topic} \n {format_instruction}',
    input_variables=['topic'],
    partial_variables={'format_instruction': parser.get_format_instructions}
)

# prompt=template.invoke({'topic':'Balck Hole'})
# result= model.invoke(prompt)
# final_result= parser.parse(result.content)
# print(final_result)



chain = template | model | parser
result= chain.invoke({'topic':'Balck Hole'})
print(result)


'''

 NOTE : StructuredOutputParser is no longer exists in langchain. StructuredOutputParser is not the recommended approach anymore in modern LangChain (v1.x). Instead of StructuredOutputParser, LangChain now recommends using structured outputs with Pydantic.
 
'''