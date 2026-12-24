from langchain_huggingface import ChatHuggingFace,HuggingFacePipeline
 

llm=HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    pipeline_kwargs=dict(
        temperature=0.9,
        max_new_tokens=100
    )
)

mode=ChatHuggingFace(llm=llm)

result=mode.invoke("where is India?")
print(result)

# When we run this file the model will be downloaded from huggingface hub and cached in your system. Next time when you run this file it will use the cached model instead of downloading it again.