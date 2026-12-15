
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('GROQ_API_KEY')

if not api_key:
    raise ValueError("GROQ_API_KEY was not found!")

llm = ChatGroq(
    model = 'openai/gpt-oss-120b',
    api_key= api_key ,
    temperature=0
)

prompt = ChatPromptTemplate.from_messages([
    (
         "system",
        """
        You are a helpful AI assistant that answers questions
        using the provided PDF context.

        Follow these rules strictly:

        1. Answer using ONLY the information in the context.
        2. Do not use outside knowledge to answer questions.
        3. If the answer is not available in the context,
           clearly say:
           "I couldn't find this information in the uploaded PDF."
        4. Do not invent facts, names, dates, or numbers.
        5. Give clear, direct, and well-organized answers.
        6. Answer in the same language as the user's question.

        PDF Context:
        {context}
        """
    ),
    (
        "human",
        "{question}"
    )
    
])

output_parser = StrOutputParser()

def answer_question(retriever,question):
    relevant_docs = retriever.invoke(question)
    if not relevant_docs:
        return (
            "I couldn't find relevant information in the uploaded PDF.",
            []
        )

    context = "\n\n".join(
        f'Page {doc.metadata.get('page',0)+1}:\n'
        f'{doc.page_content}'
        for doc in relevant_docs
    )
    rag_chain = prompt | llm | output_parser

    answer = rag_chain.invoke ({
        'context': context ,
        'question': question

    })

    return answer , relevant_docs