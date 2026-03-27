import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file from package directory
base_dir = Path(__file__).resolve().parent
dotenv_path = base_dir / ".env"
if dotenv_path.exists():
    load_dotenv(dotenv_path=dotenv_path)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MOCK_MODE = os.getenv("MOCK_MODE", "false").strip().lower() == "true"
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "mock").strip().lower()  # mock, openai, or groq

# Auto-detect available provider
if not MOCK_MODE and LLM_PROVIDER == "mock":
    if GROQ_API_KEY:
        LLM_PROVIDER = "groq"
        print("Auto-detected Groq API key - using Groq")
    elif OPENAI_API_KEY:
        LLM_PROVIDER = "openai"
        print("Auto-detected OpenAI API key - using OpenAI")
    else:
        print("No API keys found. Running in MOCK_MODE.")
        MOCK_MODE = True
        LLM_PROVIDER = "mock"

VECTOR_DB_PATH = "kisan_bandhu/rag/faiss_index"
KNOWLEDGE_BASE_DIR = "kisan_bandhu/rag/knowledge_base"
EMBEDDING_MODEL = "all-MiniLM-L6-v2" # HuggingFace local model
LLM_MODEL = "gpt-4o-mini"  # OpenAI model
GROQ_MODEL = "llama-3.3-70b-versatile"  # Groq model (current)
