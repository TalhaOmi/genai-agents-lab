# GenAI Agents Lab

Daily hands-on experiments with LLMs, RAG, LangChain, LangGraph and AI agents. Each project is small, runnable and built step by step while following YouTube tutorials.

## Progress log

| Project | Topic | Status |
|---|---|---|
| [CLI Chatbot](chat_bot.py) | LLM chat API, conversation memory, token counting, cost tracking | Done |
| RAG | Retrieval-augmented generation | Planned |
| LangChain | Chains, prompts, tools | Planned |
| LangGraph | Stateful multi-step agents | Planned |
| AI Agents | Tool-using agents | Planned |

## 1. CLI Chatbot (`chat_bot.py`)

A terminal chatbot called **MR.Man**, built with the OpenAI Python SDK pointed at Groq's OpenAI-compatible API (model: `openai/gpt-oss-20b`).

**What it demonstrates**
- Calling an LLM through the chat completions API
- Keeping conversation history (system, user and assistant messages) so the bot remembers earlier turns
- A system prompt that sets the bot's name and answer style (short and helpful)
- Counting prompt tokens with `tiktoken` and rejecting prompts longer than 10 tokens
- Tracking input, output and total tokens per session, with an estimated cost printed at the end
- Loading the API key from a `.env` file with `python-dotenv`

**How it works**
1. `ChatBot.chat()` loops, reads your input and checks the token limit.
2. `ChatBot.bot()` sends the full message history to the model and stores the reply.
3. Type `q` to quit, then `ChatBot.report()` prints the full conversation, total tokens and estimated cost.

## Setup

Requires Python 3.13 and [Pipenv](https://pipenv.pypa.io/).

```bash
pipenv install
```

Create a `.env` file in the project root (never commit it):

```
GROQ_API_KEY=your_key_here
```

Run:

```bash
pipenv run python chat_bot.py
```

## Tech stack

Python 3.13, OpenAI SDK (Groq endpoint), tiktoken, python-dotenv, Pipenv

## Roadmap

- Add a RAG pipeline over local documents
- Rebuild the chatbot with LangChain
- Build stateful agents with LangGraph
- Add tool-using AI agents

Updated daily.
