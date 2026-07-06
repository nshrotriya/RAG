import os

from langchain_classic.chains.retrieval_qa.base import RetrievalQA

# Do NOT hardcode API keys in source. Set OPENAI_API_KEY in your environment instead.
# Example (PowerShell): $env:OPENAI_API_KEY = 'sk-...'
# The library will read the key from the environment at runtime.

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, OpenAI
from langchain_community.vectorstores import FAISS

# import langchain.chains.RetrievalQA

# if __name__ == "__RAG_Chat_Pdf.py__":
def rag_chat_pdf(pdf_path):
    print("hi")
    loader = PyPDFLoader(file_path=pdf_path)
    documents = loader.load()

    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=30, separator="\n")
    docs = text_splitter.split_documents(documents)

    embeddings = OpenAIEmbeddings()
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local("faiss_index_react")

    new_vectorstore = FAISS.load_local("faiss_index_react", embeddings, allow_dangerous_deserialization=True)

    # Build RetrievalQA chain
    qa = RetrievalQA.from_chain_type(
        llm=OpenAI(),
        retriever=new_vectorstore.as_retriever(),
        chain_type="stuff"   # stuff = put all docs into prompt
    )

    res = qa.run("Give me the overview of idrac and its main features in 1 paragraph")
    print(res)


rag_chat_pdf(r"C:\\Users\\Nidhi Shrotriya\\Documents\\Learning\\idrac_user_guide.pdf")
