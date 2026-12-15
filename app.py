from transformers.masking_utils import fast_all
import os
import tempfile
import streamlit as st
from langchain_chroma import Chroma
from pdf_loader import load_pdf
from text_splitter import split_documents
from embeddings import get_embedding_model
from rag_chain import answer_question

st.set_page_config(
    page_title='AI PDF CHATBOT',
    page_icon='📚',
    layout='wide'
)
st.title ("📚 AI-Powered PDF Chatbot")
st.write('Upload a PDF and ask a question about its content')

if "retriever" not in st.session_state:
    st.session_state.retriever = None

if "messages" not in st.session_state:
    st.session_state.messages = []

uploaded_file = st.file_uploader(
    "Upload Your PDF",
    type=['PDF']
)

if uploaded_file is not None:
    if st.button('Process PDF'):
        with st.spinner("Processing Your PDF..."):
            temp_path = None

            try:
                with tempfile.NamedTemporaryFile (
                    delete=False ,
                    suffix='.pdf'
                ) as temp_file :
                    temp_file.write(uploaded_file.getvalue())
                    temp_path = temp_file.name

                documents = load_pdf(temp_path)
                chunks = split_documents(documents)
                embeddings = get_embedding_model()
                vector_store = Chroma.from_documents(
                    documents=chunks ,
                    embedding=embeddings,
                    collection_name='uploaded_pdf'
                )
                retriever = vector_store.as_retriever(
                  search_type="similarity_score_threshold",
                     search_kwargs={
                                     "k": 4,
                                     "score_threshold": 0.35 }
                )

                st.session_state.retriever = retriever
                st.session_state.messages = []

                st.success (
                    f'PDF Processed successfully!'
                    f'Created {len(chunks)} chunks.'
                )

            except Exception as error:
                st.error(f"Processing failed: {error}")
            finally:
                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)

            
for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

question = st.chat_input("Ask Smothing About Your PDF...")

if question:
    if st.session_state.retriever is None:
        st.warning('Please Upload and process a PDF First.')
    else:

        st.session_state.messages.append({
            'role':'user',
            'content': question
        })

        with st.chat_message('user'):
            st.markdown(question)
        
        with st.chat_message('assistant'):
            with st.spinner("Thinking..."):

                try:
                    answer , sources = answer_question(
                        st.session_state.retriever , 
                        question
                    )
                    st.markdown(answer)

                    pages = sorted({
                        doc.metadata.get("page",0)+1
                        for doc in sources
                    })

                    with st.expander("View Sources"):
                        st.write("Relevant PDF pages:",pages)


                        for doc in sources:
                            st.write(
                                f'Page {doc.metadata.get('page',0)+1}'
                            )
                            st.write(doc.page_content)
                    st.session_state.messages.append ({
                        'role':'assistant',
                        'content': answer
                    })
                except Exception as Error:
                    st.error(f'Answer Generation Failed : {error}')




