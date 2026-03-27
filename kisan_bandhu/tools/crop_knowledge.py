from langchain.tools import tool
from kisan_bandhu.rag.retriever import get_retrieval_chain

@tool
def crop_knowledge_tool(query: str) -> str:
    """Answers pest/disease/practice questions from the Uttarakhand ICAR knowledge base.
    Input: query (str)."""
    
    # RAG PIPELINE
    qa_chain = get_retrieval_chain()
    
    # Execute retrieval
    result = qa_chain.invoke({"input": query})
    
    # New LangChain API returns "answer" field
    answer = result.get("answer", str(result))
    return f"Expert Advice: {answer}"
