from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StructuredOutputParser
load_dotenv()
llm=HuggingFaceEndpoint(repo_id='HuggingFaceH4/zephyr-7b-beta',
                        task='text-generation')
llm=ChatHuggingFace(llm=llm)
#using dummy google model sinc hf not working
model=ChatGoogleGenerativeAI(model='gemini-2.5-flash')

#overcomes the disadvantage of jsonparser,users can define the structure of the output,users can also provide instructions for each field in the structure,which increases the chances of getting the desired output.
parser = StructuredOutputParser.from_names_and_descriptions({
    "fact_1": "the first fact about the topic",
    "fact_2": "the second fact about the topic",
    "fact_3": "the third fact about the topic"
})

template=ChatPromptTemplate.from_template(
'give me 3 facts about {topic} \n {format_instructions}',
input_variables=['topic'],
partial_variables={'format_instructions': parser.get_format_instructions()}
)

prompt=template.invoke({"topic": "black hole"})
result=model.invoke(prompt)
parsed_result=parser.parse(result.content)

print(parsed_result)