from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated,Optional

load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-2.5-flash')

class review(TypedDict):
    key_themes:Annotated[str,"write down all the key themes mentioned in the review"]
    summary: Annotated[str,"A brief summary of the review"]
    sentiment:Annotated[str,"the overall sentiment of the review, either positive, negative, or neutral"]
    pros:Annotated[Optional[list[str]],"list the positive aspects mentioned in the review"]
    cons:Annotated[Optional[list[str]],"list the negative aspects mentioned in the review"]

structured_model=model.with_structured_output(review)

result=structured_model.invoke("The Samsung Galaxy S24 is a compact flagship smartphone that delivers strong performance, a premium design, and a vibrant AMOLED display, making it ideal for everyday use and multitasking. It stands out with its smooth user experience and long-term software support, along with useful AI features that enhance productivity. However, its battery life is only average and the camera, while good, doesn’t outperform top competitors like Pixel devices. Overall, it’s a reliable and well-balanced phone, especially for users who prefer a smaller, high-quality Android device.")

print(result)