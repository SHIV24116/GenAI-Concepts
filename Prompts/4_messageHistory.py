from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.8-flash',temperature=0.7)

messages = [
    SystemMessage(content="You are a helpful assistant."),
    HumanMessage(content="Who won the world series in 2020?")
]

result= model.invoke(messages)

messages.append(AIMessage(content=result.text))

print(result.text)

## now we can integrate this type of history flow into our chatbot.py file to maintain the message history and provide context for the AI's responses.