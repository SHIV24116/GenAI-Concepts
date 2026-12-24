from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm=HuggingFaceEndpoint(
    repo_id="zai-org/GLM-5.4",
    task="text-generation"
)

model=ChatHuggingFace(llm=llm)

result=model.invoke("where is India?")
print(result)