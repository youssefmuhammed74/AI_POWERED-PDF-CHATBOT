
from langchain_chroma import Chroma
from embeddings import get_embedding_model


def create_vector_store(chunks):
    embeddings = get_embedding_model()

    vector_store = Chroma.from_documents(
        documents=chunks ,
        embedding=embeddings ,
        collection_name='pdf_documents' ,
        persist_directory='./chroma_db'
    )
    return vector_store

def create_retriever(vector_store):

    retriever = vector_store.as_retriever (
        search_type='similarity' ,
        search_kwargs = {'k':4}
    )
    return retriever

if __name__ == "__main__":
    from pdf_loader import load_pdf
    from text_splitter import split_documents

    documents = load_pdf('data/sample.pdf')
    chunks = split_documents(documents)
    vectors = create_vector_store(chunks)
    retriever = create_retriever(vectors)

    results = retriever.invoke (
        "what are the causes of high blood pressure"
    )

    for result in results :
        print(result.page_content)
        print(result.metadata)
        print('-'*50)