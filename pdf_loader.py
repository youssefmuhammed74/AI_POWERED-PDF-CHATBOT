from langchain_community.document_loaders import PyPDFLoader

def load_pdf (file_path):
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    return documents

if __name__ == '__main__':
    pdf_path = 'data/sample.pdf'
    docs = load_pdf(pdf_path)
    print(f'the number of documents is {len(docs)}')

    print("\nFirst page content:\n")
    print(docs[0].page_content)

    print("\nFirst page metadata:\n")
    print(docs[0].metadata)
