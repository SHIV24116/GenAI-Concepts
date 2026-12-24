from langchain_huggingface import HuggingFaceEmbeddings

embeddings=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2") # this model is used to convert text into vector representation. It is a small model that can be used for various tasks like semantic search, clustering, etc.

text="What is the capital of India?"
embedding_vector=embeddings.embed_query(text)
print(str(embedding_vector)) #this will give you the embedding vector for the query

#on running it will firt download the model from huggingface and then it will give you the embedding vector for the query. It will take some time to download the model for the first time. After that it will be cached and will be used for subsequent runs.