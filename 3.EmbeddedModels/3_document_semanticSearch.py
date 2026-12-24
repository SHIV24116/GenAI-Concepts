#here we will use embedding to find out from which document does a give question or sentece belong to out of a given no. od docs.
# By embedding we convert all the docs as well as the question into vectors.......then we findout the closeness of given query vector from the document vectors

from pyexpat import model

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

embedding=GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-2") 

documents=[
    "Virat Kohli is an Indian cricketer known for his aggressive batting and leadership.",
    "MS Dhoni is a former Indian captain famous for his calm demeanor and finishing skills.",
    "Sachin Tendulkar, also known as the 'God of Cricket', holds many batting records.",
    "Rohit Sharma is known for his elegant batting and record-breaking double centuries.",
    "Jasprit Bumrah is an Indian fast bowler known for his unorthodox action and yorkers."
]
query='tell me about bumrah'

doc_embedding=embedding.embed_documents(documents) #this will give you the embedding vectors for the documents
query_embedding=embedding.embed_query(query) #this will give you the embedding vector for the query

#now we will find out the closeness of query vector from the document vectors using cosine similarity
score=cosine_similarity([query_embedding], doc_embedding)[0] #this will give you the closeness score of query vector from the document vectors

index,score=sorted(list(enumerate(score)), key=lambda x:x[1])[-1]  #this will give you the index of the document which is closest to the query vector
# we want highest similarity score so -1 index(1st from back)
# enumerate() func adds a counter to an iterable
print(f"Document index: {index}, Similarity score: {score}")

#now genrating these vector embeddings evrytime is ostly so we store then in "Vector Databases"