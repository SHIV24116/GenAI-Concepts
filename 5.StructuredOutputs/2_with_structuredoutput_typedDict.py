from operator import neg

from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

model=ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.2, max_output_tokens=256)

#Schema for structured output
from typing import Optional, TypedDict, Annotated, Literal

#### TypedDict can be used for data annotation but not strictly for data validation. It allows you to define the expected structure of a dictionary, including the types of its keys and values. However, it does not enforce any runtime checks or validations on the data itself. If you want to enforce strict validation, you may need to use additional libraries or implement custom validation logic.
## for data validation we can use Pydantic models. Pydantic models allow you to define fields with specific types, constraints, and validation rules. When you create an instance of a Pydantic model, it automatically validates the input data against the defined schema and raises errors if the data does not conform to the expected structure.
class review(TypedDict):
    rating: int
    key_themes: Annotated[list[str], "Please provide a list of key themes or aspects of the product that you would like to highlight in your review."]  
    # comment: str
    Summary: Annotated[str, "Please provide a summary of your experience with the product."] #Annotated[] is a way to add metadata to the type hint. In this case, we are adding a description to the comment field, which can be used by the model to generate more relevant responses.
    sentiment: Annotated[Literal["pos", "neg"], "Please provide the sentiment of your review."] #  Literal[] is a way to specify that the field can only take on a specific set of values. In this case, we are specifying that the sentiment field can only take on the values "pos" or "neg", which can be used by the model to generate more relevant responses.
    pros: Annotated[Optional[list[str]], "Please provide a list of pros or positive aspects of the product you purchased."] # Optional[] is a way to specify that the field is optional. In this case, we are specifying that the pros field is optional, meaning that the model may or may not provide a value for this field.
     
structured_model=model.with_structured_output(review)
# .with_structured_output() is a built-in (predefined) method provided by LangChain on chat model classes—specifically defined on BaseChatModel in langchain_core
# when we use this function we dont need to define the output parser explicitly, as it is automatically generates a prompt handled by the LangChain framework. This method allows us to specify the expected structure of the model's output, ensuring that the generated response adheres to the defined schema.

result=structured_model.invoke("""I recently upgraded to the Samsung Galaxy S24 Ultra, and I must say, it’s an absolute powerhouse! The Snapdragon 8 Gen 3 processor makes everything lightning fast—whether I’m gaming, multitasking, or editing photos. The 5000mAh battery easily lasts a full day even with heavy use, and the 45W fast charging is a lifesaver.

The S-Pen integration is a great touch for note-taking and quick sketches, though I don't use it often. What really blew me away is the 200MP camera—the night mode is stunning, capturing crisp, vibrant images even in low light. Zooming up to 100x actually works well for distant objects, but anything beyond 30x loses quality.

However, the weight and size make it a bit uncomfortable for one-handed use. Also, Samsung’s One UI still comes with bloatware—why do I need five different Samsung apps for things Google already provides? The $1,300 price tag is also a hard pill to swallow.

Pros:
Insanely powerful processor (great for gaming and productivity)
Stunning 200MP camera with incredible zoom capabilities
Long battery life with fast charging
S-Pen support is unique and useful """)

print(result)