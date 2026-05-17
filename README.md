# 📄 RAG PDF Chatbot

Chat with any PDF using AI. Upload a document and ask questions about it in natural language — the app finds the relevant sections and generates accurate answers.

---

## How It Works

1. **Upload** a PDF through the web UI
2. **Indexing** — the PDF is split into chunks and converted into embeddings (vectors)
3. **Storage** — embeddings are stored in ChromaDB (an in-memory vector database)
4. **Retrieval** — when you ask a question, the most relevant chunks are found
5. **Generation** — the chunks + your question are sent to an LLM to generate an answer

---

## Two Versions

### Free Version — `rag_pdf.py`
- No API key needed
- Embeddings: `all-MiniLM-L6-v2` (HuggingFace, runs locally on CPU)
- Generation: `flan-t5-base` (HuggingFace, runs locally on CPU)
- Answers are shorter and simpler (small model)

### Paid Version — `rag_pdf_paid.py`
- Requires an OpenAI API key
- Embeddings: `text-embedding-3-small` (OpenAI)
- Generation: `gpt-4o-mini` (OpenAI)
- Higher quality answers with full conversation memory

---

## Setup

### 1. Clone the repo
```bash
git clone https://github.com/AmitZalman/Rag_pdf_Chatbot.git
cd Rag_pdf_Chatbot
```

### 2. Create a virtual environment
```bash
conda create -n pdfchat python=3.11 -y
conda activate pdfchat
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add your OpenAI key (paid version only)
Create a `.env` file in the project root:
```
OPENAI_API_KEY=sk-...
```

---

## Run

**Free version (no API key):**
```bash
python rag_pdf.py
```

**Paid version (OpenAI):**
```bash
python rag_pdf_paid.py
```

Then open [http://localhost:7860](http://localhost:7860) in your browser.

---

## Tech Stack

| Component | Free Version | Paid Version |
|---|---|---|
| UI | Gradio | Gradio |
| PDF Loader | LangChain + PyPDF | LangChain + PyPDF |
| Embeddings | HuggingFace (local) | OpenAI API |
| Vector DB | ChromaDB | ChromaDB |
| LLM | flan-t5-base (local) | GPT-4o-mini |
| Memory | Manual | LangChain ConversationBufferMemory |

---

## Example Questions to Ask

- "What is this document about?"
- "Summarize the main points."
- "What does the document say about X?"
- "Who wrote this?" / "When was this published?"
