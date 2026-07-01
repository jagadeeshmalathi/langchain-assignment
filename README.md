# Assignment 5 - LangChain with LangSmith Tracing

A simple LangChain application that sends user prompts to OpenAI's GPT-4.1-mini model and traces all calls via LangSmith.

## What It Does

- Loads API keys from a `.env` file
- Validates that both `OPENAI_API_KEY` and `LANGSMITH_API_KEY` are present before proceeding
- Accepts a prompt from the user at runtime (defaults to a fun fact about Tamil Nadu if left blank)
- Sends the prompt to `gpt-4.1-mini` via LangChain's `ChatOpenAI`
- Prints the model's response to the console
- All LangChain calls are automatically traced in LangSmith

## Prerequisites

- Python 3.9+
- An [OpenAI API key](https://platform.openai.com/api-keys)
- A [LangSmith API key](https://smith.langchain.com/)

## Setup

1. Clone the repository and navigate to the project directory.

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   LANGSMITH_API_KEY=your_langsmith_api_key_here
   LANGSMITH_TRACING=true
   LANGSMITH_PROJECT=your_project_name_here
   ```

## Usage

```bash
python main.py
```

You will be prompted to enter a question or instruction. Press Enter without typing anything to use the default prompt.

**Example session:**
```
OPENAI_API_KEY is configured.
LANGSMITH_API_KEY is configured.
LangSmith tracing: true
LangSmith project: assignment-5

Enter your prompt: What is LangChain?

Input: What is LangChain?

Output: LangChain is a framework for building applications powered by large language models...
```

## Project Structure

```
Assignment-5-LangChain/
├── main.py           # Main application entry point
├── requirements.txt  # Python dependencies
├── .env              # API keys and config (not committed)
└── README.md
```

## Dependencies

| Package | Purpose |
|---|---|
| `langchain-openai` | LangChain integration for OpenAI models |
| `langsmith` | Tracing and observability for LangChain calls |
| `python-dotenv` | Load environment variables from `.env` |
| `openai` | OpenAI Python SDK |
