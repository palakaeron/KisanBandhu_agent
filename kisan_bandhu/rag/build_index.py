import os
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
import kisan_bandhu.config as config

def build_index():
    print(f"Loading documents from {config.KNOWLEDGE_BASE_DIR}...")
    loader = DirectoryLoader(config.KNOWLEDGE_BASE_DIR, glob="**/*.txt", loader_cls=TextLoader)
    documents = loader.load()
    
    text_splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    docs = text_splitter.split_documents(documents)
    
    print(f"Creating embeddings with {config.EMBEDDING_MODEL}...")
    embeddings = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL)
    
    vectorstore = FAISS.from_documents(docs, embeddings)
    
    print(f"Saving FAISS index to {config.VECTOR_DB_PATH}...")
    vectorstore.save_local(config.VECTOR_DB_PATH)
    print("FAISS index built successfully.")

if __name__ == "__main__":
    build_index()
