from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model_name="gpt-4",temperature=0.9) #temperature is a hyperparameter that controls the randomness of the model's output. A higher temperature will result in more random(creative) outputs, while a lower temperature will result in more deterministic outputs.
                                                       #varies from 0 to 2
result=model.invoke("What is the capital of India?")

print(result) #here result will not be just the output string ...it will have many other kwargs
print(result.content) #this will give you the output string only
