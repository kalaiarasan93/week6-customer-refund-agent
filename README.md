# AI Agents – Customer Refund Workflow

## Project Overview

This project implements an AI Agent-style customer refund workflow using Python and FastAPI.

It demonstrates tool execution, asynchronous operations, human approval workflows, safety guardrails, request routing, and multi-agent orchestration.

## Key Features

### Task 1 – Tool Registry and Agent Workflow
- Five registered tools:
  - `get_order`
  - `get_customer`
  - `check_policy`
  - `draft_email`
  - `issue_refund`
- Tool schemas and risk levels.
- Agent execution with a maximum of 8 iterations.
- JSONL audit logging.
- Customer email masking in audit logs.
- Refund requests return `PENDING APPROVAL`.

### Task 2 – Asynchronous Tool Execution
- Asynchronous order, customer, and policy lookup tools.
- Parallel execution using `asyncio.gather()`.
- Sequential and parallel execution time comparison.
- Random tool failure simulation.
- Initial attempt plus a maximum of 2 retries.

### Task 3 – Safety and Human Approval
- Input validation and PII checks.
- Prompt injection detection.
- Output guard for possible payment card numbers.
- Human approval workflow for sensitive actions.
- SQLite database for pending actions.
- Approve and reject API endpoints.
- Rate limiting: maximum 5 agent runs per user per hour.

### Task 4 – Multi-Agent Routing and Orchestration
- Refund Specialist Agent.
- Order Status Specialist Agent.
- General Information Specialist Agent.
- Request classification and routing.
- 9 routing test cases with 100% accuracy.
- Parallel execution of independent tasks.
- Aggregation of results into one response.

## Technology Stack

- Python 3.14
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pydantic
- Asyncio
- Pytest

## Project Structure

```text
week6-customer-refund-agent/
│
├── app/
│   ├── agent.py
│   ├── async_tools.py
│   ├── database.py
│   ├── main.py
│   ├── orchestrator.py
│   ├── router.py
│   ├── safety.py
│   └── tools.py
│
├── tests/
│   └── test_week6.py
│
├── data/
│   └── audit.jsonl
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/kalai2693/week6-customer-refund-agent.git
```

### 2. Navigate to the project directory

```bash
cd week6-customer-refund-agent
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Run the Application

Start the FastAPI application:

```bash
uvicorn app.main:app --reload
```

Open the API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application status |
| POST | `/agent/run` | Run customer refund workflow |
| GET | `/pending-actions` | View pending actions |
| POST | `/pending-actions/{action_id}/approve` | Approve a pending action |
| POST | `/pending-actions/{action_id}/reject` | Reject a pending action |

## Run Individual Tasks

### Run the agent

```bash
python -m app.agent
```

### Run asynchronous tools

```bash
python -m app.async_tools
```

### Run the multi-agent router

```bash
python -m app.router
```

### Run the orchestrator

```bash
python -m app.orchestrator
```

## Run Tests

Execute the automated test suite:

```bash
pytest -v
```

### Test Results

**12 tests passed successfully.**

| Test Category | Result |
|---|---:|
| Tool functions | 4 passed |
| Safety checks | 3 passed |
| Routing | 3 passed |
| Async tools | 2 passed |
| Total | 12 passed |

## Important Implementation Notes

- The refund workflow records approval status; it does not process an actual payment.
- The approval and rejection endpoints update the SQLite action status.
- Rate-limit tracking is in memory and resets when the application restarts.
- The project uses simulated tool failures for retry testing.

## Author

**Kalai Arasan**

GitHub: https://github.com/kalai2693

## Project Status

Completed the Week 6 assessment implementation and uploaded the project to GitHub.