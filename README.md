# AI Agent with Tool Calling

## Overview

This project demonstrates an AI agent that uses external tools to perform tasks based on user queries. It follows an agent loop in which the model decides whether a tool is required, calls the appropriate tool, observes the result, and generates a final response.

The project uses Google's Gemini API for AI-based decision-making and tool calling.

## Features

The agent is equipped with three tools:

1. **Calculator** – Performs mathematical calculations.
2. **File Reader** – Reads text files from the project's data directory.
3. **API Lookup** – Retrieves country information, including capital, region, and population, through an external API.

## Agent Workflow

The agent follows these steps:

1. Receives a user question.
2. Determines whether a tool is required.
3. Selects the appropriate tool and generates its arguments.
4. Validates the arguments.
5. Executes the tool and observes the result.
6. Generates a final response based on the result.

The agent also handles tool failures and uses a maximum iteration limit to prevent endless execution.

## Project Structure

```text
ai-agent-tool-calling/
├── data/
│   └── sample.txt
├── docs/
│   └── execution_traces.md
├── tools/
│   ├── __init__.py
│   ├── calculator.py
│   ├── file_reader.py
│   └── api_lookup.py
├── agent.py
├── main.py
├── schemas.py
├── .env
└── .gitignore
```

## Technologies Used

- Python
- Google Gemini API
- Google Gen AI SDK
- Pydantic
- Python-dotenv
- Requests
- REST Countries API

## Setup and Execution

### 1. Clone the repository

```bash
git clone <repository-url>
cd ai-agent-tool-calling
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install google-genai pydantic python-dotenv requests
```

### 5. Configure the API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEYS=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key.

### 6. Run the agent

```bash
python main.py
```

## Execution Traces

The `docs/execution_traces.md` file contains step-by-step execution traces for three sample questions:

- Mathematical calculation using the calculator tool.
- Reading and summarising a text file.
- Handling an API request timeout.

These examples demonstrate successful tool execution and tool failure handling.

## Learning Outcome

This project demonstrates how AI agents make decisions, select and execute tools, validate arguments, handle failures, observe tool results, and generate responses through an iterative agent loop.