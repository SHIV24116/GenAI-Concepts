from langchain_core.prompts import ChatPromptTemplate

chat_template = ChatPromptTemplate([
    ('system', 'You are a helpful {domain} expert'),
    ('human', 'Explain in simple terms, what is {topic}')
])

prompt = chat_template.invoke({'domain':'cricket','topic':'Dusra'})

print(prompt)

#Same use as PromptTemplate but with a different structure for chat-based interactions. The ChatPromptTemplate allows you to define roles (system, human, etc.) and their corresponding messages, making it suitable for conversational AI applications.