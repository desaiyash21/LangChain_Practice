from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough, RunnableLambda
from dotenv import load_dotenv

load_dotenv()

model= ChatOpenRouter(model_name='openrouter/free')

parser= StrOutputParser()

prompt= PromptTemplate(
    template='Write a joke on the topic {topic}',
    input_variables=['topic']
)

joke_gen_chain= RunnableSequence(prompt, model, parser)


def word_count(text):
    return len(text.split())


parallel_chain=RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count': RunnableLambda(word_count)
})

chain= RunnableSequence(joke_gen_chain, parallel_chain)

result= chain.invoke({'topic':'AI'})

print("""{} \n word count - {}""".format(result['joke'],result['word_count']))

chain.get_graph().print_ascii()