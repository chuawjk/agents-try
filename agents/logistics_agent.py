"""
Worker B: Logistics Agent

Specializes in answering questions about transportation costs, accommodation prices,
meal budgets, and activity expenses. Uses VectorStoreIndex on logistics_prices.txt.
"""

from llama_index.core import VectorStoreIndex
from llama_index.core.tools import QueryEngineTool, ToolMetadata
from utils import load_documents_from_file
from agents.prompts import LOGISTICS_AGENT_PROMPT, LOGISTICS_TOOL_DESCRIPTION

def create_logistics_agent() -> QueryEngineTool:
    """
    Create Worker B: Logistics Agent with VectorStoreIndex
    
    This agent specializes in answering questions about Tokyo trip logistics,
    including accommodation prices, transportation costs, meal budgets,
    and daily expenses.
    
    Returns:
        QueryEngineTool: A tool wrapper for the logistics query engine
                        that the Orchestrator can call
    """
    print("[LOGISTICS AGENT] Loading logistics data...")
    
    # Load logistics guide documents from file
    documents = load_documents_from_file("logistics_prices.txt")
    
    # Create VectorStoreIndex from documents
    # This creates embeddings and prepares semantic search capability
    logistics_index = VectorStoreIndex.from_documents(
        documents,
        show_progress=True
    )
    
    # Create query engine from the index
    # similarity_top_k determines how many similar results to retrieve
    # system_prompt guides the response style and behavior
    logistics_query_engine = logistics_index.as_query_engine(
        similarity_top_k=3,
        system_prompt=LOGISTICS_AGENT_PROMPT
    )
    
    # Wrap the query engine as a tool for the Orchestrator to use
    # The Orchestrator can only interact with this agent through this tool
    logistics_tool = QueryEngineTool(
        query_engine=logistics_query_engine,
        metadata=ToolMetadata(
            name="logistics_query_tool",
            description=LOGISTICS_TOOL_DESCRIPTION,
        ),
    )
    
    print("[LOGISTICS AGENT] ✓ Vector store initialized")
    return logistics_tool
