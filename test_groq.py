
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

api_key = os.getenv('GROQ_API_KEY')

if not api_key :
    raise ValueError("GROQ_API_KEY was not found!")

llm = ChatGroq (
    model='openai/gpt-oss-120b' ,
    api_key=api_key ,
    temperature=0.7
)
response = llm.invoke(
    "Explain what retrieval - augmented generation (RAG) is"
)
print(response.content)
