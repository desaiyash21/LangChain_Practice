from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser # To extract only the direct answer text and discard the surrounding metadata
from dotenv import load_dotenv

load_dotenv()

model= ChatGoogleGenerativeAI(model='gemini-3.6-flash',thinking_level='minimal') #thinking_level can be minimal, medium or high
chain= model | StrOutputParser()
result= chain.invoke("Write a poem of 5 lines on the topic of Cricket")
cleaned_output=result.replace('**','')

print(cleaned_output)