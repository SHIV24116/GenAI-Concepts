from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

from langchain_core.prompts import PromptTemplate,load_prompt

import streamlit as st

load_dotenv()

st.header("Reasearcher Tool")

# #static prompting here..........any type of prompts(entirely user dependent)
# user_input=st.text_input("Enter your prompt here", key="prompt")

model=ChatGoogleGenerativeAI(model='gemini-3.8-flash')

## now creating dyanamic prompt:
paper_input = st.selectbox( "Select Research Paper Name", ["Attention Is All You Need", "BERT: Pre-training of Deep Bidirectional Transformers", "GPT-3: Language Models are Few-Shot Learners", "Diffusion Models Beat GANs on Image Synthesis"] )
style_input = st.selectbox( "Select Explanation Style", ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"] ) 
length_input = st.selectbox( "Select Explanation Length", ["Short (1-2 paragraphs)", "Medium (3-5 paragraphs)", "Long (detailed explanation)"] )

template = load_prompt('Prompts/template.json')

if st.button("Summarise"):
    chain = template | model   #chain is a combination of prompt template and model
    result = chain.invoke({
        'paper_input':paper_input,
        'style_input':style_input,
        'length_input':length_input
    })
    st.write(result.text)

