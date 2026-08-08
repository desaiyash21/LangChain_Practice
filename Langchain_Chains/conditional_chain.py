from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser, PydanticOutputParser
from langchain_core.runnables import RunnableBranch, RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal
from dotenv import load_dotenv


load_dotenv()

model= ChatOpenRouter(model_name='openrouter/free')

parser= StrOutputParser()

class Feedback(BaseModel):
    sentiment : Literal['positive','negative'] = Field(description='Sentiment of the feedback provided by user')

parser2= PydanticOutputParser(pydantic_object=Feedback)

prompt1= PromptTemplate(
    template='Classify the sentiment of the given feedback text either positive or negative \n {feedback} , {format_instruction}',
    input_variables=['feedback'],
    partial_variables={'format_instruction': parser2.get_format_instructions()}
)

classifier_chain= prompt1 | model | parser2

prompt2= PromptTemplate(
    template='Write an appropriate response to this positive feedback \n {feedback}',
    input_variables=['feedback']
)

prompt3= PromptTemplate(
    template='Write an appropriate response to this negative feedback \n {feedback}',
    input_variables=['feedback']
)

branch_chain=RunnableBranch(
    (lambda x:x.sentiment=='positive' , prompt2 | model | parser),
    (lambda x:x.sentiment=='negative' , prompt3 | model | parser),
    RunnableLambda(lambda x: "Could not classify sentiment")
)

chain= classifier_chain | branch_chain

result= chain.invoke({'feedback':'This is a terrible smartphone'})

print(result)

chain.get_graph().print_ascii()