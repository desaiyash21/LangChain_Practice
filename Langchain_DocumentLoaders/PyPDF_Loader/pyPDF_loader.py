
from langchain_community.document_loaders import PyPDFLoader

loader= PyPDFLoader('dl-curriculum.pdf')

docs= loader.load()

print("Page Content : \n",docs[0].page_content)

print("Metadata : \n",docs[0].metadata)