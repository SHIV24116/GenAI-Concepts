from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()
model = ChatGoogleGenerativeAI(model='gemini-3.8-flash',temperature=0.7)

chat_history=[
    SystemMessage(content="You are a helpful assistant.")
]

while True:
    user_input = input("Enter your prompt: ")

    #chat_history.append({"role": "user", "content": user_input})
    chat_history.append(HumanMessage(content=user_input))

    
    if user_input.lower() == 'exit':
        break
    result = model.invoke(chat_history)

    #chat_history.append({"role": "assistant", "content": result.text})
    chat_history.append(AIMessage(content=result.text))

print("AI:", result.text)