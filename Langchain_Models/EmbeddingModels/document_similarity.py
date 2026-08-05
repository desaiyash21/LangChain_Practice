from langchain_huggingface import HuggingFaceEndpointEmbeddings
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

load_dotenv()

embedding= HuggingFaceEndpointEmbeddings(model='sentence-transformers/all-MiniLM-L6-v2')

documents= [
    "Virat Kohli is an Indian Cricketer known for his aggressive batting and leadership.",
    "MS Dhoni is a former Indian captain famous for his demeanor and finishing skills.",
    "Sachin Tendulkar, also known as the 'God Of the Cricket', holds many batting records.",
    "Jasprit Bumrah is an Indian fast bowler known for his unorthodox action and yorkers."
    ]

query= "Tell me about Sachin."

docs_embedd= embedding.embed_documents(documents)
query_embedd= embedding.embed_query(query)

scores= cosine_similarity([query_embedd],docs_embedd)[0]

index, score =sorted(list(enumerate(scores)),key=lambda x:x[1])[-1]

print(query)
print(documents[index])
print("Similarity Score is :",score)

