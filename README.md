# Harnessing Agentic SDLC: From Solo Devs to Unified Teams

Code examples from the blog post: [Harnessing Agentic SDLC: From Solo Devs to Unified Teams](https://www.onemancrew.dev/blog/harnessing-agentic-sdlc-from-solo-devs-to-unified-teams)

## 📦 Installation

### 1. Create a virtual environment (recommended)

```bash
python -m venv agentic_env

# Windows
.\agentic_env\Scripts\activate

# macOS / Linux
source agentic_env/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Set environment variables

```bash
# Required for LangChain / OpenAI examples
export OPENAI_API_KEY="your_openai_api_key"

# Required for GitHub integration example
export GITHUB_TOKEN="your_github_token"

# Optional for simulation example
export SIMCITY_API_KEY="your_api_key"

# Optional for code analysis example
export AI_MODEL="bigcode/starcoder"
```

## 📁 Files

| File | Description |
|------|-------------|
| `agentic_sdlc_example.py` | Orchestrating AI agents with LangChain for collaborative code generation and review |
| `complex_system_simulation.py` | Complex system simulation using CrewAI with Transformer-based decision making |
| `agentic_system.py` | Trustworthy microservice-based agentic system with logging and modular design |
| `ai_code_analysis.py` | Transformer-based code analysis for automated code review and optimization |
| `agentic_sdlc_team_workflow.py` | AI-powered CI/CD integration with CrewAI and GitHub using CodeLlama |
| `requirements.txt` | Python dependencies |

## 🚀 Usage

```bash
# Run the LangChain workflow example
python agentic_sdlc_example.py

# Run the code analysis example
python ai_code_analysis.py

# Run the agentic system example
python agentic_system.py
```

## ⚙️ Requirements

- Python 3.8+
- GPU recommended for Transformer model inference
- API keys for OpenAI / GitHub as needed

## 📝 Blog Post

Read the full article: [Harnessing Agentic SDLC: From Solo Devs to Unified Teams](https://www.onemancrew.dev/blog/harnessing-agentic-sdlc-from-solo-devs-to-unified-teams)
