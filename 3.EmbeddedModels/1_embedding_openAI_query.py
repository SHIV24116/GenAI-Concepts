from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()
embedding=OpenAIEmbeddings(model_name="text-embedding-3-large", dimensions=32) 
 #dimension is the size of the embedding vector. It varies from model to model. For example, text-embedding-3-large has a dimension of 3072(max), while text-embedding-3-small has a dimension of 1536.

embedding_vector=embedding.embed_query("What is the capital of India?") #this will give you the embedding vector for the query
print(str(embedding_vector))


#To get the embedding vector for a document, you can use the embed_documents() method. This method takes a list of documents as input and returns a list of embedding vectors.
documents=[
    "India is a country in South Asia.",
    " It is the seventh-largest country by land area and the second-most populous country in the world."
]
result=embedding.embed_documents(documents)
print(result) #this will give you the embedding vectors for the documents