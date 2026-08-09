from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableLambda, RunnableBranch
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenRouter(model_name='openrouter/free')

parser= StrOutputParser()

prompt1= PromptTemplate(
    template='Write a deatiled report on the topic {topic}',
    input_variables=['topic']
)

prompt2= PromptTemplate(
    template='Write a summary of the following text \n {text}',
    input_variables=['text']
)

report_gen_chain= RunnableSequence(prompt1, model, parser)

branch_chain=RunnableBranch(
    (lambda x: len(x.split())>500 , RunnableSequence(prompt2, model, parser)),
    RunnablePassthrough(),

)

chain= RunnableSequence(report_gen_chain, branch_chain)

result= chain.invoke({'topic':'AI'})

print(result)

chain.get_graph().print_ascii()

