from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
from typing import Annotated, Optional, Literal
from pydantic import BaseModel, Field

load_dotenv()

llm= HuggingFaceEndpoint(
    repo_id='openai/gpt-oss-120b',
    task='text-generation'
)

model= ChatHuggingFace(llm=llm)

prompt=ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. You must respond strictly in JSON matching the requested pydantic schema including only the keys from schema."),
    ("human", "{input}")
])

class Review(BaseModel):

    key_themes: list[str] =Field(description="Write down all the key theme discussed in the review in a list")
    summary: str = Field(description="A brief summary of the review")
    sentiment: Literal["Postive","Negative"]= Field(description= "Return sentiment of the review either Positive or  Negative")
    pros: list[str]= Field(default=None,description="Write down all the pros inside a list")
    cons: list[str]= Field(default=None,description="Write down all the cons inside a list")

structured_model= model.with_structured_output(Review, method='json_mode')

chain= prompt | structured_model


result=chain.invoke({"input":"The hardware is great, but the software feels bloated. There are too many pre-installed apps that I can't remove. Also, the UI looks outdated compared to other brands. Hoping for a software update to fix this."})

print(result)