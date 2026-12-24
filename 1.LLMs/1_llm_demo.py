from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
llm=OpenAI(model_name="gpt-3.5-turbo", temperature=0.9)

# .invoke() is very inportant 
result=llm.invoke("What is the capital of India?") 

print(result)