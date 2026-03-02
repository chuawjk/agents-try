"""
Tokyo Travel & Budget Planner - Main CLI Application

This is the entry point for the multi-agent travel planning system.
It orchestrates the setup and runs the interactive CLI loop.
"""

from agents import (
    create_sightseeing_agent,
    create_logistics_agent,
    create_orchestrator_agent,
)
from agents.config import setup_llm_and_embeddings, setup_langfuse
from data import CULTURE_GUIDE_CONTENT, LOGISTICS_PRICES_CONTENT
from utils import create_mock_files


def display_welcome_screen():
    """Display welcome message and system overview."""
    print("\n" + "="*70)
    print("Tokyo Travel & Budget Planner - Multi-Agent System")
    print("="*70)
    print("""
╔════════════════════════════════════════════════════════════════════╗
║  This system uses multiple AI agents to help plan your Tokyo trip: ║
║  1. Sightseeing Agent: Answers about temples, museums, parks      ║
║  2. Logistics Agent: Answers about prices, transport, budgets     ║
║  3. Orchestrator Agent: Coordinates and synthesizes responses     ║
║                                                                    ║
║  Ask natural questions like:                                      ║
║  - "Plan a 3-day trip with a $500 budget"                        ║
║  - "What temples should I visit?"                                ║
║  - "How much do hotels cost?"                                    ║
║  - "What's the best itinerary for 2 days?"                       ║
╚════════════════════════════════════════════════════════════════════╝
""")


def run_travel_planner_cli(agent):
    """
    Run the interactive CLI loop for the Travel & Budget Planner
    
    The user can ask questions and the orchestrator agent will handle them
    by routing to the appropriate worker agents.
    
    Args:
        agent: AgentRunner instance for the orchestrator
    """
    display_welcome_screen()
    
    while True:
        print("\n" + "-"*70)
        try:
            user_query = input("\n📍 You: ").strip()
            
            if not user_query:
                continue
            
            if user_query.lower() in ["exit", "quit", "bye"]:
                print("\n👋 Thank you for using Tokyo Travel Planner. Safe travels!")
                break
            
            print("\n🤖 [ORCHESTRATOR] Processing your request...\n")
            
            # Send query to orchestrator agent
            # The agent will automatically route to appropriate worker(s)
            response = agent.query(user_query)
            
            print(f"\n✈️  [PLANNER RESPONSE]:")
            print("-" * 70)
            print(response)
            print("-" * 70)
            
        except KeyboardInterrupt:
            print("\n\n👋 Exiting... Thank you for using Tokyo Travel Planner!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
            print("Please try another question or type 'exit' to quit.")


def main():
    """
    Main function to orchestrate the entire system setup.
    
    Steps:
    1. Create mock data files
    2. Initialize LLM and embeddings
    3. Create worker agents
    4. Create orchestrator agent
    5. Start CLI loop
    """
    print("="*70)
    print("Tokyo Travel & Budget Planner - Multi-Agent System Setup")
    print("="*70)
    
    # Step 1: Create mock data files
    print("\n[STEP 1/4] Creating mock data files...")
    create_mock_files(CULTURE_GUIDE_CONTENT, LOGISTICS_PRICES_CONTENT)
    
    # Step 2: Setup LLM and embeddings
    print("\n[STEP 2/4] Initializing OpenAI LLM and Embeddings...")
    llm, embed_model = setup_llm_and_embeddings()
    print(f"✓ LLM initialized ({getattr(llm, 'model', 'configured model')})")
    print("✓ Embeddings initialized (OpenAI Embeddings)")

    # Optional: Setup Langfuse observability
    langfuse_enabled = setup_langfuse()
    if langfuse_enabled:
        print("✓ Langfuse tracing enabled (OpenTelemetry instrumentation active)")
    else:
        print("ℹ️  Langfuse tracing disabled (set LANGFUSE_PUBLIC_KEY and LANGFUSE_SECRET_KEY to enable)")
    
    # Step 3: Create worker agents
    print("\n[STEP 3/4] Creating Worker Agents...")
    sightseeing_tool = create_sightseeing_agent()
    logistics_tool = create_logistics_agent()
    
    # Step 4: Create orchestrator agent
    print("\n[STEP 4/4] Creating Orchestrator Agent...")
    orchestrator_agent = create_orchestrator_agent(
        sightseeing_tool, logistics_tool, llm
    )
    
    print("\n" + "="*70)
    print("✨ All agents initialized successfully!")
    print("="*70)
    
    # Step 5: Start CLI loop
    run_travel_planner_cli(orchestrator_agent)


if __name__ == "__main__":
    main()
