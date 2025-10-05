# Parrot Agent

An experimental project for exploring AWS Bedrock and PydanticAI capabilities. This repository demonstrates how to build AI agents using the PydanticAI framework with AWS Bedrock's Claude models.

**⚠️ Note:** This is an experimental repository for learning and testing purposes only. It is not intended for production use.

## What is this?

This project showcases the creation of multiple AI agents using PydanticAI and AWS Bedrock:

- **Parrot Agent**: A playful agent that rephrases user input with humor and whimsy
- **Overexplainer Agent**: An agent that breaks down concepts into elaborate, humorous explanations

The agents demonstrate key PydanticAI concepts including:
- Agent creation and configuration
- Tool integration (agents calling other agents as tools)
- AWS Bedrock integration with Claude models
- Streaming responses
- CLI interaction

## Setup

### Prerequisites

- Python 3.10 or higher
- AWS Bedrock access with Claude model permissions
- UV package manager (recommended) or pip

### Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd parrot-agent
   ```

2. Install dependencies:
   
   Using UV (recommended):
   ```bash
   uv sync
   ```
   
   Or using pip:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the root directory with your AWS credentials:
   ```
   AWS_BEARER_TOKEN_BEDROCK=your_bearer_token_here
   AWS_REGION=us-east-1
   MODEL_NAME=global.anthropic.claude-sonnet-4-5-20250929-v1:0
   ```

4. Configure AWS credentials:
   Ensure your AWS credentials are properly configured either through the `.env` file or using AWS CLI configuration.

## Repository Structure

```
ai-mcp-test/
├── main.py                      # Simple entry point (not actively used)
├── pyproject.toml               # Project dependencies and metadata
├── README.md                    # This file
├── uv.lock                      # Dependency lock file
└── src/
    ├── __init__.py              # Package initialization
    ├── config.py                # Configuration management with Pydantic Settings
    ├── custom_client.py         # AWS Bedrock client setup
    ├── explainer_agent.py       # Agent that explains PydanticAI concepts
    ├── main.py                  # Main application entry point
    ├── overexplainer_agent.py   # Agent that over-explains concepts humorously
    └── parrot_agent.py          # Main interactive agent
```

### Key Files

- **`src/main.py`**: The main application entry point that initializes logging with Logfire and runs the parrot agent in CLI mode
- **`src/custom_client.py`**: Configures the AWS Bedrock client with retry logic and initializes the Claude model
- **`src/parrot_agent.py`**: The primary interactive agent that uses the overexplainer agent as a tool
- **`src/overexplainer_agent.py`**: A supporting agent that provides elaborate explanations
- **`src/config.py`**: Configuration management using Pydantic Settings (currently not actively used in main flow)

## How to Run

### Running the Parrot Agent (Interactive CLI)

The main way to interact with the project is through the parrot agent CLI:

```bash
uv run src/main.py
```

This will start an interactive CLI session where you can chat with the parrot agent. The agent will:
1. Take your input
2. Use the overexplainer agent to elaborate on your message
3. Respond with a playful, rephrased version

### Notes

- The application uses Logfire for observability and instrumentation
- AWS Bedrock requests are configured with adaptive retry logic (up to 10 attempts)
- The current setup uses Claude Sonnet 4.5 model via AWS Bedrock

## Dependencies

Main dependencies:
- **pydantic-ai**: Framework for building AI agents with type safety
- **pydantic-settings**: Configuration management
- **python-dotenv**: Environment variable loading
- **boto3**: AWS SDK for Python (implicit dependency via pydantic-ai)
- **logfire**: Observability and instrumentation

## Development

This is an experimental project, so feel free to:
- Modify agent prompts in the respective agent files
- Add new agents following the existing patterns
- Experiment with different AWS Bedrock models
- Add new tools to agents
- Try streaming responses (commented example in `src/main.py`)

---

**Happy experimenting! 🦜**
