# Tokyo Travel & Budget Planner - Multi-Agent System

A toy multi-agent travel planner built with LlamaIndex and OpenAI, demonstrating agent orchestration with specialized worker agents.

## Architecture

- **Orchestrator Agent**: Routes queries to specialized workers using function calling
- **Sightseeing Agent**: VectorStoreIndex over Tokyo attractions, temples, museums, parks
- **Logistics Agent**: VectorStoreIndex over pricing, budgets, transportation costs

## Quick Start

### 1. Setup Environment

```bash
# Create conda environment
conda create -n agents-try python=3.12
conda activate agents-try

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure OpenAI API Key

```bash
# Copy example env file
cp .env.example .env

# Edit .env and add your OpenAI API key
OPENAI_API_KEY=sk-your-api-key-here
```

### 3. Run the App

```bash
python travel_planner_app.py
```

Ask questions like:
- "Plan a 3-day trip to Tokyo with a budget of $500"
- "What temples should I visit?"
- "How much do hotels cost?"

## Optional: Local Langfuse Observability

Track all LLM calls, embeddings, and agent interactions with Langfuse.

### 1. Start Local Langfuse Server

```bash
# In a separate terminal
git clone https://github.com/langfuse/langfuse.git
cd langfuse
docker compose up -d
```

Wait 2-3 minutes for services to start, then open http://localhost:3000

### 2. Get API Keys

1. Open http://localhost:3000 and create an account
2. Create a project
3. Go to Settings → API Keys
4. Copy the Public Key and Secret Key

### 3. Configure Langfuse

Add to your `.env`:

```env
LANGFUSE_PUBLIC_KEY=pk-lf-your-public-key
LANGFUSE_SECRET_KEY=sk-lf-your-secret-key
LANGFUSE_BASE_URL=http://localhost:3000
```

### 4. Run with Tracing

```bash
python travel_planner_app.py
```

View traces at http://localhost:3000 - you'll see all LLM calls, tool invocations, and agent reasoning!

## Project Structure

```
agents-try/
├── travel_planner_app.py    # Main CLI app
├── data.py                   # Mock knowledge base content
├── utils.py                  # Shared utilities
├── agents/
│   ├── config.py            # LLM & Langfuse setup
│   ├── sightseeing_agent.py # Worker A
│   ├── logistics_agent.py   # Worker B
│   ├── orchestrator_agent.py # Coordinator
│   └── prompts.py           # Agent system prompts
├── requirements.txt          # Python dependencies
└── .env                      # API keys (not committed)
```

## Tech Stack

- **LlamaIndex**: Agent framework with VectorStoreIndex
- **OpenAI**: LLM (gpt-3.5-turbo) and embeddings
- **Langfuse**: OpenTelemetry-based observability (optional)
- **Python 3.12+**

## License

MIT
