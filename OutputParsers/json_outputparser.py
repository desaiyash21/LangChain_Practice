from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenRouter(model_name='openrouter/free')


parser= JsonOutputParser()

template1= PromptTemplate(
    template='Give me the name, age and city of a fictional person \n {format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)


# prompt= template1.format()
# result= model.invoke(prompt)
# final_result= parser.parse(result.content)
# print(final_result)
# print(type(final_result))


chain= template1 | model | parser

result= chain.invoke({})

print(result)