from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()
#outputparsers are used for llm which doesnt support structured output. They are used to parse the output of the llm into a specific format. In this example, we are using the StrOutputParser to parse the output of the llm into a string format.
#output parsers are used to parse(format) the output of the llm into a specific format. In this example, we are using the StrOutputParser to parse the output of the llm into a string format.
#chains are used to chain multiple prompts together. In this example, we are chaining the first prompt to the llm, then parsing the output of the llm, then chaining the second prompt to the llm, and then parsing the output of the llm again. This allows us to create a more complex workflow where we can use the output of one prompt as the input for another prompt.
model=ChatGoogleGenerativeAI(model='gemini-2.0-flash')

#1st prompt for llm ->detailed report
template1=ChatPromptTemplate.from_template(
    'write a detailed report about {topic}'
)

#2nd prompt for llm ->summary of the report
template2=ChatPromptTemplate.from_template(
    'write a 5 line summary of the following report: {report}'
)

parser=StrOutputParser()

chain=template1 | model | parser | template2 |model | parser
result=chain.invoke({'topic':"black hole"})
print(result)