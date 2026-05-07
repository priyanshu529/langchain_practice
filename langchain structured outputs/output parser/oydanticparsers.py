from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-2.0-flash')

class Person(BaseModel):
    name: str = Field(description="the name of the person")
    age: int = Field(description="the age of the person")
    city: str = Field(description="the city where the person lives")

parser=PydanticOutputParser(pydantic_object=Person)
template=ChatPromptTemplate.from_template(
    'give me the name,age and city of a fictional {place} person  \n {format_instructions}',
    partial_variables={'format_instructions': parser.get_format_instructions()}
)
prompt=template.invoke({"place": "indian"})
result=model.invoke(prompt)
parsed_result=parser.parse(result.content)
print(parsed_result)