from langchain_google_genai import ChatGoogleGenerativeAI
#from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

from langchain_core.output_parsers import JsonOutputParser

load_dotenv()

# llm= HuggingFaceEndpoint(
#     repo_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
#     task="text-generation"
# )
# model = ChatHuggingFace(llm=llm)

model= ChatGoogleGenerativeAI(model='gemini-3.8-flash')

parser = JsonOutputParser()

template= PromptTemplate(
    template='Give me the name, age and city of a fictional person \n {format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction': parser.get_format_instruction()}   # Due to this the prompt becomes: "Give me the name, age and city of a fictional person \n Resturn a JSON object."
)

# prompt =template.format()
#result=model.invoke(prompt)
## Or
chain = template | model | parser
result = chain.invoke({})
 
print(result)

## flaw of Output Parser is that we can not enforce any Schema