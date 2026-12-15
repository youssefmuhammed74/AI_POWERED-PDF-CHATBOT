from langchain_huggingface import HuggingFaceEmbeddings

def get_embedding_model():
    embeddings = HuggingFaceEmbeddings(
        model_name ='sentence-transformers/all-MiniLM-L6-v2' ,
        model_kwargs = {'device':'cpu'},
        encode_kwargs = {'normalize_embeddings':True}
    )   
    return embeddings

if __name__ == "__main__":
    model = get_embedding_model()
    text = 'what are the causes of high blood pressure and explain the rag system'
    vector = model.embed_query(text)
    print('vector dimensions:',len(vector))
    print('first 10 values:',vector[:10])