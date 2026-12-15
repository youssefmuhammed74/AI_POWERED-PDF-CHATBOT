from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_documents(documents):

    text_splitter = RecursiveCharacterTextSplitter (
        chunk_size = 110 ,
        chunk_overlap =10 , 
        length_function = len ,
        separators=["\n\n","\n"," ",""]
    )
    chunks = text_splitter.split_documents(documents)
    return chunks

if __name__ == '__main__':
    from pdf_loader import load_pdf
    docs = load_pdf('data/sample.pdf')
    chunks = split_documents(docs)
    print (f'the number of Documents is {len(docs)}')
    print (f'the number of Chunks is {len(chunks)}')

    print("\nFirst chunk:\n")
    print(chunks[0].page_content)

    print("\nFirst chunk metadata:\n")
    print(chunks[0].metadata)

