#pydantic makes sure that the integrity of the data is maintained and it also provides a way to easily convert data between different formats. It also provides a way to validate data and ensure that it meets certain criteria. In this example, we are using pydantic to create a student model and then we are creating a new student object and then we are converting it to a dictionary and then we are creating a new student object from the dictionary.
from pydantic import BaseModel

class student(BaseModel):
    name: str ='gay'

new_student = {}

st = student(**new_student)

print(st)