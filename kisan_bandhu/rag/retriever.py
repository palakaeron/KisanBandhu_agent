import os
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
import kisan_bandhu.config as config

class SimpleRetrievalChain:
    """Simple RAG chain compatible with LangChain 1.x API."""
    def __init__(self, vectorstore, llm):
        self.vectorstore = vectorstore
        self.llm = llm
    
    def invoke(self, input_dict):
        query = input_dict.get("input", "")
        docs = self.vectorstore.similarity_search(query, k=3)
        doc_text = "\n\n".join([doc.page_content for doc in docs])
        
        system_msg = SystemMessage(content="You are an expert agricultural advisor for Uttarakhand. Answer questions based on the provided knowledge base.")
        human_msg = HumanMessage(content=f"Knowledge base:\n{doc_text}\n\nQuestion: {query}")
        
        response = self.llm.invoke([system_msg, human_msg])
        
        return {"answer": response.content}

def get_retrieval_chain():
    embeddings = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL)
    
    # Check if index exists, if not build it (lazy initialization)
    if not os.path.exists(config.VECTOR_DB_PATH):
        from kisan_bandhu.rag.build_index import build_index
        build_index()

    vectorstore = FAISS.load_local(
        config.VECTOR_DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    if config.MOCK_MODE:
        print("[RETRIEVAL MODE] Using mock LLM for retrieval tool")
        class MockRetrievalLLM:
            def invoke(self, messages):
                return AIMessage(content="Mock retrieval answer: Refer to local ICAR guidelines and consult your nearest KVK.")
        llm = MockRetrievalLLM()
    elif config.LLM_PROVIDER == "groq":
        print(f"[RETRIEVAL MODE] Using Groq API with model {config.GROQ_MODEL}")
        llm = ChatGroq(model=config.GROQ_MODEL, temperature=0, api_key=config.GROQ_API_KEY)
    else:
        print(f"[RETRIEVAL MODE] Using OpenAI API with model {config.LLM_MODEL}")
        llm = ChatOpenAI(model=config.LLM_MODEL, temperature=0, api_key=config.OPENAI_API_KEY)

    return SimpleRetrievalChain(vectorstore, llm)
