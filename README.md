# 📄 AI-Powered PDF Chatbot

Chat with your PDF documents. Upload a PDF, ask questions in natural language, and get answers grounded in the document's content using **Retrieval-Augmented Generation (RAG)**.

---

## ✨ Features

- 📥 Load and parse PDF files
- ✂️ Split documents into semantic chunks
- 🧠 Generate embeddings and store them in a vector database
- 🔍 Retrieve the most relevant chunks for each question
- ⚡ Fast LLM responses powered by **Groq**
- 💬 Simple chat interface via `app.py`

## 🏗️ How It Works

```
PDF ──► pdf_loader ──► text_splitter ──► embeddings ──► vector_store
                                                            │
User question ──► rag_chain ◄── relevant chunks ◄───────────┘
                      │
                      ▼
                 Groq LLM ──► Answer
```

1. **Load**: the PDF is read and its text extracted.
2. **Split**: the text is divided into overlapping chunks.
3. **Embed**: each chunk is converted into a vector.
4. **Store**: vectors are saved in a vector store for similarity search.
5. **Retrieve and answer**: for each question, the top matching chunks are passed to the LLM as context.

## 📁 Project Structure

| File | Purpose |
|------|---------|
| `app.py` | Application entry point / chat UI |
| `pdf_loader.py` | Loads and extracts text from PDFs |
| `text_splitter.py` | Splits text into chunks |
| `embeddings.py` | Creates embeddings for the chunks |
| `vector_store.py` | Stores and searches vectors |
| `rag_chain.py` | Connects retrieval with the LLM |
| `test_groq.py` | Quick test for the Groq API connection |
| `Pipfile` | Project dependencies |

## 🛠️ Tech Stack

- **Language:** Python
- **LLM:** Groq API
- **Framework:** [LangChain]
- **Embeddings:** [sentence-transformers/all-MiniLM-L6-v2]
- **Vector Store:** [Chroma]
- **UI:** [Streamlit]

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- [Pipenv](https://pipenv.pypa.io/)
- A [Groq API key](https://console.groq.com/)

### Installation

```bash
git clone https://github.com/youssefmuhammed74/AI_POWERED-PDF-CHATBOT.git
cd AI_POWERED-PDF-CHATBOT
pipenv install
pipenv shell
```

### Configuration

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_api_key_here
```

Verify the connection:

```bash
python test_groq.py
```

### Run

```bash
[streamlit run app.py]   # or: python app.py
```

## 💡 Usage

1. Start the app.
2. Upload a PDF.
3. Ask a question, for example: *"Summarize the main points of chapter 2."*
4. Get an answer based on the document.

## 🗺️ Roadmap

- [ ] Support multiple PDFs at once
- [ ] Show source page numbers with each answer
- [ ] Add chat history / memory
- [ ] Docker support
<img width="1913" height="885" alt="image" src="https://github.com/user-attachments/assets/ba714066-894d-42e3-ad52-eb14ea2c322b" />

## 👤 Author

**Youssef Muhammed**
[GitHub](https://github.com/youssefmuhammed74)

## 📜 License

[MIT](LICENSE)
