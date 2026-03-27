# Smart Bug Fixer Agent

A multi-agent system built using Google Agent Development Kit (ADK) that automatically analyzes, fixes, and tests buggy Python code using LLM-powered agents.

---

## Project Overview

The Smart Bug Fixer Agent simulates an automated debugging pipeline. It takes buggy Python code as input and performs:

- Bug analysis
- Code fixing
- Test case generation
- Validation through mental execution

This project demonstrates how multi-agent workflows can be orchestrated using:

- SequentialAgent
- LoopAgent
- LlmAgent
- Shared state management

---

## Project Structure

```
SMART_BUG_FIXER_AGENT/
│
├── backend/
│   └── agent.py
│
└── README.md
```

---

## Architecture

The system uses a sequential pipeline with looping:

```
Analyzer → FixAndTest → Result
```

---

## Agent Workflow

### 1. Analyzer Agent

- Reads input code from shared state
- Identifies bugs, edge cases, and runtime issues
- Stores output in `state["analysis"]`

---

### 2. FixAndTest Agent (Combined)

This agent performs multiple responsibilities in a single call:

- Fixes the buggy code
- Handles edge cases
- Generates test cases
- Mentally executes the tests
- Returns:
  - Fixed code
  - Test cases
  - Execution result (SUCCESS / FAIL)

---

### 3. Loop Agent

- Wraps the FixAndTest agent
- Enables iterative refinement
- Currently limited to 1 iteration to control API usage

---

## State Management

Agents communicate using a shared state dictionary:

```
state["code"]          # Input buggy code
state["analysis"]      # Bug analysis
state["final_output"]  # Final result
```

---

## Callback Initialization

A callback ensures the initial code is set before execution:

```python
def update_initial_topic_state(callback_context):
    if 'code' not in callback_context.state:
        callback_context.state['code'] = buggy_code
```

---
## Example

### Input

```python
def calculate_average(numbers):
    return sum(numbers) / len(numbers)

avg = calculate_average([])
print(avg)
```

### Issue

- Division by zero when input list is empty

---

### Expected Output

```
FIXED_CODE:
def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

TESTS:
- calculate_average([1,2,3]) → 2
- calculate_average([]) → 0

RESULT:
SUCCESS
```

---

## Setup and Execution

### 1. Activate Virtual Environment

Windows:
```
myenv\Scripts\activate
```

Linux/Mac:
```
source myenv/bin/activate
```

---

### 2. Run ADK Web Server

```
adk web
```

---

### 3. Open in Browser

```
http://127.0.0.1:8000
```

---