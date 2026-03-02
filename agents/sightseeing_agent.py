"""
Worker A: Sightseeing Agent

Specializes in answering questions about Tokyo's temples, museums, parks,
and cultural attractions. Uses VectorStoreIndex on culture_guide.txt.
"""

from llama_index.core import VectorStoreIndex
from llama_index.core.tools import QueryEngineTool, ToolMetadata
from utils import load_documents_from_file
from agents.prompts import SIGHTSEEING_AGENT_PROMPT, SIGHTSEEING_TOOL_DESCRIPTION

def create_sightseeing_agent() -> QueryEngineTool:
    """
    Create Worker A: Sightseeing Agent with VectorStoreIndex
    
    This agent specializes in answering questions about Tokyo's temples,
    museums, parks, and cultural attractions.
    
    Returns:
        QueryEngineTool: A tool wrapper for the sightseeing query engine
                        that the Orchestrator can call
    """
    print("\n[SIGHTSEEING AGENT] Loading culture guide...")
    
    # Load culture guide documents from file
    documents = load_documents_from_file("culture_guide.txt")
    
    # Create VectorStoreIndex from documents
    # This creates embeddings and prepares semantic search capability
    sightseeing_index = VectorStoreIndex.from_documents(
        documents,
        show_progress=True
    )
    
    # Create query engine from the index
    # similarity_top_k determines how many similar results to retrieve
    # system_prompt guides the response style and behavior
    sightseeing_query_engine = sightseeing_index.as_query_engine(
        similarity_top_k=3,
        system_prompt=SIGHTSEEING_AGENT_PROMPT
    )
    
    # Wrap the query engine as a tool for the Orchestrator to use
    # The Orchestrator can only interact with this agent through this tool
    sightseeing_tool = QueryEngineTool(
        query_engine=sightseeing_query_engine,
        metadata=ToolMetadata(
            name="sightseeing_query_tool",
            description=SIGHTSEEING_TOOL_DESCRIPTION,
        ),
    )
    
    print("[SIGHTSEEING AGENT] ✓ Vector store initialized")
    return sightseeing_tool
