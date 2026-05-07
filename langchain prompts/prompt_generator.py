
from langchain_core.prompts import PromptTemplate



template = PromptTemplate(
    template="""
You are an expert research analyst.

Task: Summarize the following research paper with high accuracy and clarity.

INPUT PAPER:
{paper}

INSTRUCTIONS:
- Style: {style}
- Length: {length}
- Maintain factual correctness (do NOT hallucinate)
- If information is missing, explicitly state "Not specified in the paper"

OUTPUT FORMAT:

1. Title:
2. Core Idea (2-3 sentences):
3. Problem Statement:
4. Methodology:
5. Key Findings / Results:
6. Contributions:
7. Limitations:
8. Real-world Applications:
9. Simple Explanation (ELI5):

Ensure the summary is structured, concise, and easy to read.
""",
    input_variables=["paper", "style", "length"],
    validate_template=True
)

template.save("template.json")