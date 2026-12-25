from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
# chat template
chat_template = ChatPromptTemplate([
    ('system','You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])

chat_history = []
# load chat history
with open('chat_history.txt') as f:
    chat_history.extend(f.readlines())

print(chat_history)

# create prompt
prompt = chat_template.invoke({'chat_history':chat_history, 'query':'Where is my refund'})

##We can use thus messages Placeholder code flow to load the chat history from a file and pass it to the prompt template. This allows us to maintain the context of the conversation and provide more relevant responses from the AI model.
# # Example Use code:
# while True:
#     user_input = input("Enter your prompt: ")
#     if user_input.lower() == "exit":
#         break

#     # 1. Build the prompt using chat_history + the new query
#     prompt = chat_template.invoke({
#         "chat_history": chat_history,
#         "query": user_input
#     })

#     # 2. Pass `prompt` to the model
#     result = model.invoke(prompt)
#     print("AI:", result.content)

#     # 3. Now save both the user message and AI reply into chat_history for the next turn
#     chat_history.append(HumanMessage(content=user_input))
#     chat_history.append(AIMessage(content=result.content))
print(prompt)

