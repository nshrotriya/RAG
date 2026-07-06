# RAG

## RAG_Chat_Pdf.py

RAG_Chat_Pdf.py is a small example script that:

- Loads a PDF file using PyPDFLoader
- Splits the document into chunks (CharacterTextSplitter)
- Creates OpenAI embeddings (OpenAIEmbeddings)
- Builds a FAISS vector store and saves it locally
- Loads the vector store and runs a LangChain RetrievalQA chain (OpenAI LLM) to answer a sample query

Quick usage

1) Set your OpenAI API key in the environment (do NOT hardcode it in source):

- PowerShell (temporary for session):
  $env:OPENAI_API_KEY = 'sk-...'

- Windows (permanent):
  setx OPENAI_API_KEY "sk-..."

2) Install likely dependencies (adjust for your environment):

pip install langchain langchain-community langchain-openai langchain-text-splitters faiss-cpu

3) Run the script:

python RAG_Chat_Pdf.py

Notes

- The script currently uses a hardcoded PDF path; edit the final call or modify the script to accept a CLI argument to process a different PDF.
- The FAISS index is saved locally as `faiss_index_react`.
- Secrets were removed from the source file before committing. Keep API keys outside of code.

If you want, can update the script to accept CLI args and example Docker/venv instructions.