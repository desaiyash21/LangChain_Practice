from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenRouter(model_name='openrouter/free')

class Person(BaseModel):
    name :str =Field(description='Name of the person')
    age : int = Field(gt=18, description='Age of the person')
    city : str = Field(description='Name of the city of the person belongs to')

parser= PydanticOutputParser(pydantic_object=Person)

template= PromptTemplate(
    template='Give name, age and city of fictional {place} person \n {format_instruction}',
    input_variables=['place'],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

# prompt=template.invoke({'place':'indian'})
# result= model.invoke(prompt)
# final_result= parser.parse(result.content)
# print(final_result)

chain= template | model | parser

result= chain.invoke({'place':'indian'})
print(result)