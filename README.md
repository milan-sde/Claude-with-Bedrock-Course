# Claude with AWS Bedrock - Learning Course

This repository documents my hands-on work exploring Claude-style application patterns using the Amazon Bedrock API through a local development setup.

The primary chat model is served through **GROQ API** (`openai/gpt-oss-120b`). **Floci** is used as a local AWS emulator to mimic Amazon Bedrock Runtime, so the Python notebooks can call Bedrock-compatible `boto3` APIs without a real AWS account or Docker-based AWS setup.

Request flow:

```text
Notebook / Python app
        |
        | boto3 Bedrock Runtime client
        v
Floci emulator (http://127.0.0.1:4566)
        |
        | Floci proxy backend
        v
GROQ API
```

## Work completed

### 1. Local Bedrock setup with Floci and GROQ

- Configured `boto3` to use a local `bedrock-runtime` endpoint.
- Used Floci as a Bedrock-compatible emulator on Windows.
- Configured Floci proxy mode to forward model requests to GROQ API.
- Used `openai/gpt-oss-120b` as the model served through GROQ.
- Added a basic Bedrock `converse` API test in [`test_bedrock.py`](test_bedrock.py).
- Documented the original Windows setup in [`setup.md`](setup.md).

### 2. Working with the Bedrock API

[`Working_with_API.ipynb`](Working_with_API.ipynb) covers:

- Creating a `boto3` Bedrock Runtime client.
- Maintaining conversation history with user and assistant messages.
- Sending follow-up questions with the complete message context.
- Demonstrating how missing conversation history changes model behavior.
- Using system prompts.
- Configuring generation settings such as temperature.
- Streaming model responses.

### 3. Prompt evaluation and dataset generation

[`02_PromptEvaluation.ipynb`](02_PromptEvaluation.ipynb) implements:

- Reusable helpers for user messages, assistant messages, and chat calls.
- AWS-related task dataset generation.
- Structured JSON output from the model.
- Prompt techniques for Python, JSON, and regular-expression tasks.
- Stop sequences and temperature configuration.
- Parsing generated model output into Python objects.

The generated examples are stored in [`dataset.json`](dataset.json).

### 4. Tool use

[`04_ToolUse.ipynb`](04_ToolUse.ipynb) demonstrates Bedrock tool use from setup through multi-step workflows:

- Defining normal Python functions as model-callable tools.
- Describing tools with JSON schemas.
- Handling `toolUse` blocks in model responses.
- Running tool functions and returning results to the model.
- Maintaining multi-turn tool conversations.
- Using several tools in one conversation.
- Batch tool calls.
- Extracting structured data.
- Building a text editor-style tool example.
- Handling Floci stub responses and model errors.

### 5. Retrieval-Augmented Generation (RAG)

[`05_RAG.ipynb`](05_RAG.ipynb) implements a complete RAG learning flow:

- Splitting documents into chunks.
- Creating local embeddings with FastEmbed.
- Performing semantic similarity search.
- Using BM25 lexical search.
- Combining vector and lexical retrieval.
- Reranking retrieved context.
- Applying contextual retrieval techniques.
- Sending the best retrieved context to the GROQ-backed chat model.

Embeddings run locally. The GROQ API through Floci provides the chat model.

### 6. Model Context Protocol (MCP)

[`mcp_demo/06_MCP.ipynb`](mcp_demo/06_MCP.ipynb) and [`mcp_demo/mcp_server.py`](mcp_demo/mcp_server.py) build a small document assistant with MCP:

- MCP tools for reading and editing documents.
- MCP resources for listing documents and reading individual documents.
- MCP prompts for reusable document-formatting instructions.
- An MCP client connected to the server.
- A Bedrock-compatible chat call through Floci and GROQ.
- Use of MCP tool results in the model conversation.

The MCP demo uses `MCPServer` from MCP Python SDK version 2.

## Repository structure

```text
02_PromptEvaluation.ipynb  Prompt and structured dataset experiments
04_ToolUse.ipynb           Bedrock tool-use examples
05_RAG.ipynb               RAG, embeddings, search, and reranking
06_MCP.ipynb               MCP client/server lesson
Working_with_API.ipynb     Bedrock chat API experiments
dataset.json               Generated AWS task examples
test_bedrock.py            Basic local Bedrock smoke test
setup.md                   Detailed Floci and GROQ setup
mcp_demo/                 MCP server and lesson notebook
src/                       Python package source
workspace/                 Small development workspace
pyproject.toml             Python dependencies and project metadata
uv.lock                    Reproducible uv dependencies
```

## Prerequisites

- Windows
- Python 3.12 or newer
- [`uv`](https://docs.astral.sh/uv/)
- A GROQ API key
- Floci for Windows

Install `uv`:

```powershell
winget install --id=astral-sh.uv -e
```

Install project dependencies:

```powershell
uv sync
```

The project dependencies include `boto3`, `fastembed`, `rank-bm25`, `numpy`, `mcp`, and Jupyter support.

## Start Floci

Run Floci with the GROQ proxy backend configured:

```powershell
$env:FLOCI_SERVICES_BEDROCK_RUNTIME_BACKEND="proxy"
$env:FLOCI_SERVICES_BEDROCK_RUNTIME_PROXY_URL="https://api.groq.com/openai/v1"
$env:FLOCI_SERVICES_BEDROCK_RUNTIME_PROXY_API_KEY="YOUR_GROQ_API_KEY"
$env:FLOCI_SERVICES_BEDROCK_RUNTIME_PROXY_DEFAULT_MODEL="openai/gpt-oss-120b"
$env:FLOCI_SERVICES_BEDROCK_RUNTIME_PROXY_PASSTHROUGH="true"

.\floci-aws-windows-amd64.exe
```

Floci should listen on `http://127.0.0.1:4566`.

## Run the smoke test

With Floci running:

```powershell
uv run test_bedrock.py
```

## Open the notebooks

```powershell
uv run jupyter lab
```

Open the notebooks and run the cells from top to bottom. For RAG and MCP, use the setup instructions inside the relevant notebook as well.

## Technologies used

- Python 3.12
- `boto3`
- Amazon Bedrock Runtime API shape
- GROQ API
- Floci local AWS emulator
- FastEmbed
- BM25 and NumPy
- Model Context Protocol (MCP)
- Jupyter notebooks
- `uv`
