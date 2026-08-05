from langchain_huggingface import HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding= HuggingFaceEndpointEmbeddings(model='sentence-transformers/all-MiniLM-L6-v2')

document= ["Delhi is the capital of India",
            "Kolkata is the capital of West Bengal",
            "Paris is the capital of France"]
# text= "Delhi is the capital if India"

# vector= embedding.embed_query(text)
vector= embedding.embed_documents(document)

print(str(vector))