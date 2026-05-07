from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableBranch,RunnableLambda
load_dotenv()
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Literal

model1=ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.9, max_output_tokens=2048)

parser=StrOutputParser()
class feedback(BaseModel):
    sentiment: Literal['positive', 'negative']=Field(description="the sentiment of the text")


parser2=PydanticOutputParser(pydantic_object=feedback)
prompt1= PromptTemplate.from_template(
    "calssify the sentiment of the following text as positive, negative \n: {text},{format_instructions}",
    partial_variables={"format_instructions": parser2.get_format_instructions()}
)

classifier_chain=prompt1 | model1 | parser2


prompt2=PromptTemplate.from_template(
    "write an appropriate response to this positive feedback:\n {feedback}"
        )


prompt3=PromptTemplate.from_template(
    "write an appropriate response to this negative feedback:\n {feedback}"
        )



branch_chain=RunnableBranch(
    (lambda x:x.sentiment=='positive',prompt2 |model1 |parser),
    (lambda x:x.sentiment=='negative',prompt3 |model1 |parser),
    RunnableLambda(lambda x: "invalid sentiment") 
)

chain=classifier_chain | branch_chain
result=chain.invoke({'text': "I love this product!"})

print(result)
chain.get_graph().print_ascii()