# Day 7 — Smart Order Support Agent

An advanced customer-support agent built with **LangGraph**. It routes customer requests, calls Python tools, checks order/refund data from CSV files, creates human-support tickets, and generates a clear response.

## Project structure

```text
Day-7/
├── Data/
│   └── Data/
│       ├── orders.csv
│       └── tests.csv
├── app.py
├── graph.py
├── tools.py
├── requirements.txt
└── README.md
```

The `support_tickets.csv` file is created automatically when a customer asks for human support.

## Features

- Intent routing: order status, refund, FAQ, or human support.
- Order lookup from a CSV dataset.
- Rule-based refund eligibility check.
- Human-in-the-loop handoff through support-ticket creation.
- LangGraph workflow with separate routing, action, and response nodes.
- Optional local LLM response generation through Ollama.
- Safe fallback responses if Ollama is not installed, running, or configured.
- No paid API key is required.

## Requirements

- Python 3.10 or newer
- VS Code or another Python editor
- Optional: Ollama for local LLM-powered response wording

## Setup

Open a terminal in the `Day-7` project folder.

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Optional: enable a local LLM with Ollama

Install Ollama from https://ollama.com/download, then run:

```powershell
ollama pull qwen2.5:1.5b
```

The default model is `qwen2.5:1.5b`. To use another installed Ollama model, set the environment variable:

```powershell
$env:OLLAMA_MODEL="your-model-name"
```

The project still runs without Ollama. In that case, it uses verified fallback messages from the tools.

### 4. Run the agent

```powershell
python app.py
```

## Try these test messages

| Customer message | Expected behavior |
|---|---|
| `Where is my order ORD-1001?` | Looks up order status |
| `Can I get a refund for ORD-1002?` | Checks refund eligibility |
| `I want to talk to a human` | Creates a support ticket |
| `How long does delivery take?` | Answers the delivery FAQ |
| `Where is order ORD-9999?` | Explains that the order was not found |

Use `exit` to close the application.

## Sample business rules

- Only orders marked `return_eligible = yes` and with status `Delivered` are eligible to request a refund.
- Eligibility is not the same as approval. The agent never claims that money has been refunded.
- Human-support requests are written to `Data/Data/support_tickets.csv` with status `OPEN`.
- The CSV data is sample data only. No real orders, payments, or refunds are processed.

## How the LangGraph workflow works

```text
Customer message
      |
      v
route_request
(detect intent + order ID)
      |
      v
execute_action
(call the matching Python tool)
      |
      v
generate_response
(local Ollama model or safe fallback)
      |
      v
     END
```

## Concepts learned on Day 7

1. **StateGraph** — represents an agent workflow as connected nodes.
2. **State** — carries the customer message, detected intent, tool result, and final response.
3. **Nodes** — separate responsibilities into small functions.
4. **Tools** — perform real application tasks such as reading order data and creating tickets.
5. **Intent routing** — selects the correct business operation based on the user's request.
6. **Human handoff** — saves requests that need a person to review.
7. **Fallback handling** — keeps the application usable when the local model is unavailable.

## Important files

- `app.py` — command-line chat interface.
- `graph.py` — LangGraph state and workflow.
- `tools.py` — CSV lookup, refund rules, FAQ, and ticket creation.
- `Data/Data/orders.csv` — sample order records.
- `Data/Data/tests.csv` — manual test scenarios.
- `requirements.txt` — Python dependencies.

## Limitations

This is an educational prototype. It does not connect to a real store, payment gateway, courier, or customer database. Before production use, add authentication, privacy controls, secure database storage, audit logs, and verified business APIs.
