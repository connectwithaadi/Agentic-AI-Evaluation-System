# Agentic AI Evaluation System

> Building, testing, and evaluating AI agents beyond just their final responses.


## Overview

An AI agent giving the correct answer doesn't necessarily mean it performed the task correctly.

Did it choose the right tools? Were the arguments passed correctly? Did it follow the intended execution plan? Did it complete the task without unnecessary steps?

**Agentic AI Evaluation System** is a hands-on project designed to evaluate AI agents at both the response and execution levels.

The project implements a refund-support AI agent using LangChain and Groq, then evaluates its behavior using DeepEval's agent evaluation metrics.

Rather than evaluating only the final response, the system examines tool usage, arguments, execution efficiency, planning, adherence, answer correctness, and overall task completion.

## What This Project Demonstrates

- Building tool-calling AI agents using LangChain.
- Integrating Groq LLMs into an agent workflow.
- Implementing structured outputs using Pydantic.
- Managing conversational state using LangGraph checkpointing.
- Evaluating agent execution traces using DeepEval.
- Testing tool selection and argument correctness.
- Measuring planning quality and task completion.
- Analyzing evaluation scores to identify weaknesses in agent behavior.

## Architecture

The project follows two connected workflows:

**1. Agent Execution**

A user submits a refund request. The agent identifies the customer, retrieves purchase history, checks eligibility, calculates the refund, and issues a simulated refund ticket when appropriate.

**2. Agent Evaluation**

The evaluation pipeline executes predefined test scenarios, captures agent traces and tool calls, and evaluates the results using seven DeepEval metrics.

```mermaid
flowchart TD
    A[User Request] --> B[LangChain Refund Agent]
    B --> C[Groq LLM]
    C --> D{Tool Required?}
    D -->|Yes| E[Agent Tools]
    E --> F[Purchase History]
    E --> G[Date Validation]
    E --> H[Refund Calculation]
    E --> I[Refund Ticket]
    F --> B
    G --> B
    H --> B
    I --> B
    D -->|No| J[Final Response]
    B --> K[LangGraph Checkpoint]
    J --> L[Structured Answer]

    M[Evaluation Dataset] --> N[DeepEval]
    N --> B
    B --> O[Execution Traces and Tool Calls]
    O --> P[Seven Evaluation Metrics]
    L --> P
    P --> Q[Evaluation Reports]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| LangChain | Agent creation and orchestration |
| Groq | LLM inference |
| GPT-OSS 20B | Agent and evaluation model |
| LangGraph | Agent state and checkpointing |
| Pydantic | Structured response validation |
| DeepEval | Agent evaluation framework |
| uv | Dependency and environment management |

## Agent Capabilities

The project implements a refund-support agent with four tools:

| Tool | Responsibility |
|---|---|
| `get_user_purchase_history` | Retrieve customer purchase history |
| `get_today_date` | Retrieve the current date |
| `calculate_right_refund` | Calculate the refund amount |
| `issue_refund_ticket` | Generate a simulated refund ticket |

### Refund Validation Rules

Before issuing a refund, the agent is instructed to:

1. Identify the customer using their username.
2. Verify that the purchase was made within the permitted 30-day window.
3. Refund only the items explicitly requested.
4. Verify that the requested items were actually purchased.
5. Calculate the eligible refund amount.
6. Issue a refund ticket only when the request satisfies the conditions.

The agent uses a structured Pydantic response:

- `answer`: User-facing response.
- `conversation`: Indicates whether the conversation should continue.

## Evaluation Framework

The system uses **seven DeepEval metrics** to assess different dimensions of agent performance.

| Metric | What It Evaluates |
|---|---|
| Task Completion | Whether the agent successfully completes the assigned task |
| Step Efficiency | Whether the agent avoids unnecessary execution steps |
| Plan Quality | Whether the agent creates an appropriate execution plan |
| Plan Adherence | Whether the agent follows its intended plan |
| Argument Correctness | Whether the correct arguments are passed to tools |
| Tool Correctness | Whether the agent selects the expected tools |
| Answer Correctness | Whether the final response matches the expected outcome |

### Evaluation Dataset

The project currently uses eight test cases covering different refund-support scenarios, including:

- Missing customer information.
- Valid refund requests.
- Refund eligibility checks.
- Requests involving specific purchased items.
- Requests involving multiple items.
- Unknown customer accounts.
- Requests for items that were never purchased.
- Information requests that should not trigger a refund.

Each test case contains expected behavior against which the agent's actual execution is evaluated.

## Evaluation Results

The following results are from an eight-test-case evaluation run.

### Aggregate Performance

| Evaluation Metric | Average Score | Pass Rate | Passed |
|---|---:|---:|---:|
| Task Completion | 0.92 | 87.50% | 7/8 |
| Step Efficiency | 0.97 | 87.50% | 7/8 |
| Plan Quality | 0.28 | 0.00% | 0/8 |
| Plan Adherence | 0.88 | 87.50% | 7/8 |
| Argument Correctness | 0.62 | 25.00% | 2/8 |
| Tool Correctness | 0.77 | 50.00% | 4/8 |
| Answer Correctness | 0.51 | 50.00% | 4/8 |

### Key Observations

**1. Strong Task Completion**

The agent achieved an average task completion score of 0.92, passing seven out of eight test cases.

**2. High Execution Efficiency**

Step efficiency reached 0.97, indicating that the agent generally completed tasks without unnecessary steps.

**3. Planning Needs Improvement**

Plan quality scored 0.28, with none of the eight cases meeting the configured threshold. This highlights an important area for improvement in the agent's planning behavior.

**4. Tool Usage and Arguments**

Tool correctness achieved a 0.77 average score, while argument correctness scored 0.62. These results indicate opportunities to improve tool selection and parameter accuracy.

**5. Answer Reliability**

Answer correctness achieved a 0.51 average score. Improving the alignment between agent responses and expected outcomes remains an important objective.

## Evaluation Screenshots

The following screenshots show actual evaluation outputs from the project.

### 1. Argument, Tool & Answer Correctness

![Aggregate evaluation metrics](screenshots/Screenshot%202026-10-15%20180821.png)

### 2. Individual Test Case Analysis

![Test case evaluation breakdown](screenshots/Screenshot%202026-10-15%20180840.png)

### 3. Evaluation Execution

![DeepEval evaluation progress](screenshots/Screenshot%202026-10-15%20180859.png)

### 4. Task Completion, Planning & Efficiency

![Agent execution evaluation results](screenshots/Screenshot%202026-10-15%20180917.png)

## Project Structure

```text
Agentic-AI-Evaluation-System/
│
├── agent/
│   ├── agent.py
│   ├── data.py
│   ├── models.py
│   ├── objects.py
│   ├── prompts.py
│   └── tools.py
│
├── evaluations/
│   ├── answer_correctness.py
│   ├── argument_correctness.py
│   ├── dataset.py
│   ├── eval_all.py
│   ├── model.py
│   ├── plan_adherence.py
│   ├── plan_quality.py
│   ├── step_efficiency.py
│   ├── task_completion.py
│   └── tool_correctness.py
│
├── screenshots/
│   ├── Screenshot 2026-10-15 180821.png
│   ├── Screenshot 2026-10-15 180840.png
│   ├── Screenshot 2026-10-15 180859.png
│   └── Screenshot 2026-10-15 180917.png
│
├── src/
│
├── .env
├── .gitignore
├── .python-version
├── pyproject.toml
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.12+
- uv package manager
- Groq API key

### 1. Clone the Repository

```bash
git clone https://github.com/connectwithaadi/Agentic-AI-Evaluation-System.git

cd Agentic-AI-Evaluation-System
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Never commit your API key or `.env` file.

### 4. Run the Refund Agent

```bash
cd agent
uv run python agent.py
```

### 5. Run Individual Evaluations

From the project root:

```bash
uv run python evaluations/task_completion.py
```

Other evaluation scripts:

```bash
uv run python evaluations/step_efficiency.py

uv run python evaluations/plan_quality.py

uv run python evaluations/plan_adherence.py

uv run python evaluations/argument_correctness.py

uv run python evaluations/tool_correctness.py

uv run python evaluations/answer_correctness.py
```

To run the combined evaluation pipeline:

```bash
uv run python evaluations/eval_all.py
```

*Note: Evaluation scripts make LLM API calls. Running the complete evaluation multiple times may incur API usage costs.*

## Model Configuration

The project uses Groq for both agent execution and LLM-based evaluation.

| Component | Configuration |
|---|---|
| Agent Model | `openai/gpt-oss-20b` |
| Evaluation Model | `openai/gpt-oss-20b` |
| Provider | Groq |
| Agent Integration | LangChain ChatGroq |
| Evaluation Integration | DeepEval custom LLM wrapper |

Using the same model for agent execution and evaluation provides a consistent provider setup. However, evaluator judgments are still model-based and should be interpreted alongside actual traces and expected results.

## Current Limitations

- The refund workflow uses sample in-memory purchase data.
- Refund ticket generation is simulated; it does not connect to a real payment provider.
- Refund eligibility is primarily controlled through agent instructions rather than an independent production validation service.
- The evaluation dataset currently contains eight scenarios.
- LLM-based evaluation scores can vary across runs.
- Plan quality and argument correctness need further improvement.
- The project is an experimental evaluation system, not a production-ready refund platform.

## Future Improvements

- Improve agent planning and execution consistency.
- Strengthen tool argument validation.
- Expand the evaluation dataset with more edge cases.
- Add adversarial and prompt-injection test scenarios.
- Compare multiple LLM providers and models.
- Introduce regression testing across agent versions.
- Track evaluation results across experiments.
- Add persistent storage and richer evaluation dashboards.
- Improve evaluator reliability through human-reviewed reference cases.

## Learning Outcomes

This project explores an important aspect of modern AI engineering:

**Building an AI agent is only the beginning. Understanding, measuring, and improving its behavior is what makes it reliable.**

The goal is to move beyond response-based evaluation and develop a deeper understanding of how agentic systems plan, use tools, execute tasks, and make decisions.

---

## Author

**Aadi | connectwithaadi**

AI & Machine Learning | Generative AI | Agentic AI | Backend Engineering

GitHub: [@connectwithaadi](https://github.com/connectwithaadi)

---

<p align="center">
  <b>Built to understand not just what an AI agent answers, but how it works.</b>
</p>
