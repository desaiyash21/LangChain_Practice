from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenRouter(model_name='openrouter/free')

parser= StrOutputParser()

prompt1= PromptTemplate(
    template='Write a tweet about the topic {topic}',
    input_variables=['topic']
)

prompt2= PromptTemplate(
    template='Write a linkedin post about the topic {topic}',
    input_variables=['topic']
)

parallel_chain= RunnableParallel(
    {'tweet':RunnableSequence(prompt1, model, parser),
    'linkedin':RunnableSequence(prompt2, model, parser)}
)

result= parallel_chain.invoke({'topic':'AI'})

print(result)

# print("Tweet : ", result['tweet'])


# print("Linkedin : ", result['linkedin'])

parallel_chain.get_graph().print_ascii()