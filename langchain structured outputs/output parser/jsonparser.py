from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
load_dotenv()
llm=HuggingFaceEndpoint(repo_id='HuggingFaceH4/zephyr-7b-beta',
                        task='text-generation')
llm=ChatHuggingFace(llm=llm)
model=ChatGoogleGenerativeAI(model='gemini-2.5-flash')
parser=JsonOutputParser()

template=ChatPromptTemplate.from_template(
    'give me 5 facts about {topic} \n {format_instructions}',
    partial_variables={'format_instructions': parser.get_format_instructions()}
)

# prompt=template.invoke({})

# result=model.invoke(prompt)

# parsed_result=parser.parse(result.content)

chain =template | model | parser
result=chain.invoke({'topic':"black hole"})
print(result)

print(type(result))

#disadvantage,in jsonparser the llm decides the schema(structure of the dictionary,users may not get desired result,
#try running (give me 5 facts about {topic}),topic:black hole