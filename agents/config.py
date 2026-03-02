"""
Configuration module for LLM and embedding models

Handles the initialization of OpenAI LLM and embedding models used by all agents.
"""

import os
from llama_index.core import Settings
from llama_index.llms.openai import OpenAI
from llama_index.embeddings.openai import OpenAIEmbedding
from dotenv import load_dotenv


def setup_langfuse() -> bool:
    """
    Optionally enable Langfuse tracing for all LlamaIndex calls.
    
    Uses OpenTelemetry instrumentation via LlamaIndexInstrumentor to automatically
    trace all LlamaIndex operations (LLM calls, embeddings, queries, etc.).

    Returns:
        bool: True when Langfuse was successfully enabled, False otherwise.
    """
    public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
    secret_key = os.getenv("LANGFUSE_SECRET_KEY")
    # Support both LANGFUSE_HOST (our naming) and LANGFUSE_BASE_URL (official SDK naming)
    base_url = os.getenv("LANGFUSE_BASE_URL") or os.getenv("LANGFUSE_HOST", "http://localhost:3000")

    if not public_key or not secret_key:
        return False

    try:
        # Set Langfuse environment variables
        os.environ["LANGFUSE_PUBLIC_KEY"] = public_key
        os.environ["LANGFUSE_SECRET_KEY"] = secret_key
        os.environ["LANGFUSE_BASE_URL"] = base_url
        
        # Initialize Langfuse client and verify connection
        from langfuse import get_client
        langfuse = get_client()
        
        if not langfuse.auth_check():
            print("⚠️  Langfuse authentication failed. Please check your credentials and host.")
            return False
        
        # Initialize OpenInference LlamaIndex instrumentation
        # This automatically captures all LlamaIndex operations via OpenTelemetry
        from openinference.instrumentation.llama_index import LlamaIndexInstrumentor
        LlamaIndexInstrumentor().instrument()
        
        return True
    except ImportError as exc:
        print(f"⚠️  Langfuse LlamaIndex integration not available.")
        print(f"   Install: pip install langfuse openinference-instrumentation-llama-index")
        print(f"   Error: {exc}")
        return False
    except Exception as exc:
        print(f"⚠️  Langfuse initialization failed: {exc}")
        return False


def setup_llm_and_embeddings():
    """
    Initialize OpenAI LLM and Embeddings from environment variables.
    
    Configures global LlamaIndex Settings with the initialized models.
    
    Returns:
        Tuple of (llm, embed_model)
        
    Raises:
        ValueError: If OPENAI_API_KEY environment variable is not set
    """
    # Load variables from .env if present
    load_dotenv()

    # Load API key from environment (set via .env file or export)
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY environment variable not set. "
            "Please set it in .env file or as an environment variable."
        )
    
    # Initialize OpenAI LLM
    llm = OpenAI(model="gpt-5-nano", api_key=api_key)
    
    # Initialize OpenAI Embeddings
    embed_model = OpenAIEmbedding(api_key=api_key)
    
    # Configure global Settings for LlamaIndex
    Settings.llm = llm
    Settings.embed_model = embed_model
    
    return llm, embed_model
