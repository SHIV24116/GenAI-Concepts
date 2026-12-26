from typing import TypedDict

#difference b/w dict and typed Dict is that TypedDict allows you to specify the types of the values in the dictionary, while a regular dict does not enforce any type constraints.

class Person(TypedDict):
    name: str
    age: int
    email: str

new_person: Person = {
    "name": "Alice",
    "age": 30,
    "email": "alice@example.com"
}