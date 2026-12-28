# ## Some models can not give structured Output by default so we use Ouput parsers for them

# from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from dotenv import load_dotenv
# from langchain_core.prompts import PromptTemplate

# load_dotenv()

# llm= HuggingFaceEndpoint(
#     repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
#     task="text-generation"
# )
# model = ChatHuggingFace(llm=llm)
# # 1st prompt
# template1= PromptTemplate(
#     template='Write a 5 line report on {topic}',
#     input_variables=['topic']
# )
# # 2nd prompt
# template2= PromptTemplate(
#     template='Write a 5 line summary on the following text. /n {text}',
#     input_variables=['text']
# )
# prompt1= template1.invoke({'topic':'Black Hole'})
# result=model.invoke(prompt1)
# prompt2 = template2.invoke({'text':result.content})
# result1=model.invoke(prompt2)
# print(result1.content)


## Using  StrOutput parser and chains
from langchain_google_genai import ChatGoogleGenerativeAI
#from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

from langchain_core.output_parsers import StrOutputParser

load_dotenv()

# llm= HuggingFaceEndpoint(
#     repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
#     task="text-generation"
# )
# model = ChatHuggingFace(llm=llm)

model= ChatGoogleGenerativeAI(model='gemini-3.8-flash')

# 1st prompt
template1= PromptTemplate(
    template='Write a 5 line report on {topic}',
    input_variables=['topic']
)
# 2nd prompt
template2= PromptTemplate(
    template='Write a 5 line summary on the following text. /n {text}',
    input_variables=['text']
)

parser = StrOutputParser()

chain= template1 | model | parser | template2 | model | parser

result=chain.invoke({'topic':'Blackhole'})

print(result)