from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Student(BaseModel):
    name: str = "Unknown" #to set a default value
    age: Optional[int] = None #to make the field optional
    email: EmailStr # EmailStr is a special type provided by Pydantic that validates whether the input string is a valid email address. If the input is not a valid email, Pydantic will raise a validation error.
    # Field is a special function provided by Pydantic that allows you to specify additional constraints and metadata for a field. 
    cgpa: float= Field(ge=0.0, le=10.0,default=5.0, description="Cumulative Grade Point Average") #ge=0.0 means the value must be greater than or equal to 0.0, and le=10.0 means the value must be less than or equal to 10.0. If the input value is outside this range, Pydantic will raise a validation error.

new_student={'name': 'John Doe', 'email': 'john.doe@example.com', 'cgpa': 3.5}  #agar name me koi integer ya float value pass krte h to pydantic will raise a validation error, ensuring that the data adheres to the defined schema.

student=Student(**new_student)

# we are using the ** operator to unpack the new_student dictionary and pass its key-value pairs as keyword arguments to the Student model. This allows us to create a new instance of the Student model with the provided data.
# Here student is a pydantic instance .....we can convert it to dictionary and can output explicit prameters

student_dict=dict(student) 
student_json=student.model_dump_json() # or can also covert to json

print(student_dict['name'])