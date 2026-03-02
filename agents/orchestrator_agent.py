"""
Orchestrator Agent

Coordinates the Sightseeing and Logistics worker agents.
Uses a function-calling capable orchestrator to intelligently route queries.
"""

import asyncio

from llama_index.core.tools import QueryEngineTool
from llama_index.llms.openai import OpenAI
from llama_index.core.agent import AgentWorkflow
from agents.prompts import ORCHESTRATOR_AGENT_PROMPT


class OrchestratorRunner:
    """Small compatibility wrapper so app code can call `query(...)` synchronously."""

    def __init__(self, workflow: AgentWorkflow):
        self.workflow = workflow

    def query(self, user_query: str) -> str:
        async def _run_query() -> object:
            handler = self.workflow.run(user_msg=user_query)
            return await handler

        result = asyncio.run(_run_query())
        response = getattr(result, "response", None)
        return str(response) if response is not None else str(result)

def create_orchestrator_agent(
    sightseeing_tool: QueryEngineTool,
    logistics_tool: QueryEngineTool,
    llm: OpenAI
) -> OrchestratorRunner:
    """
    Create the Orchestrator Agent using FunctionCallingAgentWorker
    
    The Orchestrator:
    - Has access ONLY to the two worker agents as tools
    - Does NOT have direct access to the raw data files
    - Decides which worker(s) to call based on the user's question
    - Synthesizes responses from multiple workers
    
    The agent uses OpenAI's function calling to intelligently route
    questions to the appropriate worker(s).
    
    Args:
        sightseeing_tool: QueryEngineTool for the Sightseeing Agent
        logistics_tool: QueryEngineTool for the Logistics Agent
        llm: OpenAI LLM instance
        
    Returns:
        OrchestratorRunner: High-level wrapper for easy interaction with the agent
    """
    print("\n[ORCHESTRATOR AGENT] Initializing AgentWorkflow...")

    # LlamaIndex >= 0.11 style orchestrator
    # The workflow automatically routes tool calls based on tool metadata + prompt.
    workflow = AgentWorkflow.from_tools_or_functions(
        tools_or_functions=[sightseeing_tool, logistics_tool],
        llm=llm,
        verbose=False,
        system_prompt=ORCHESTRATOR_AGENT_PROMPT,
    )

    # Wrap workflow in a simple synchronous query interface for CLI usage
    agent = OrchestratorRunner(workflow)
    
    print("[ORCHESTRATOR AGENT] ✓ Initialized with access to:")
    print("  - Sightseeing Query Tool")
    print("  - Logistics Query Tool")
    print("[ORCHESTRATOR AGENT] ✓ Ready to coordinate worker agents")
    
    return agent
