from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()
model=ChatAnthropic(model_name="claude-v1",temperature=0.9) #temperature is a hyperparameter that controls the randomness of the model's output. A higher temperature will result in more random(creative) outputs, while a lower temperature will result in more deterministic outputs.

result=model.invoke("What is the capital of India?")
print(result)