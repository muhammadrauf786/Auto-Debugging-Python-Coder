# Product Requirements Document (PRD)

**Project Title:** Self-Correction Coding Agent (Auto Debugging Python Coder)
**Category:** Python - AI Agents & Orchestration
**Target Audience:** AI Researchers, Python Developers.

## 1. Executive Summary & Objective
The Auto Debugging Python Coder is an AI agent loop that attempts to write a Python script to solve a prompt, executes the generated code in a subprocess, and if an exception occurs, feeds the `stderr` back into the LLM to write a corrected version. The loop continues until the code executes without errors or a maximum retry limit is reached.

## 2. Core Features & Capabilities
- **Code Generation:** Takes a natural language prompt and asks the LLM to output pure Python code.
- **Execution Engine:** Uses Python's `subprocess` to safely run the generated code and capture `stdout` and `stderr`.
- **Self-Correction Loop:** Parses error tracebacks and automatically prompts the LLM to fix the bug, creating an iterative improvement cycle.
- **Circuit Breaker:** Implements a maximum retry limit (e.g., 3 tries) to prevent infinite loops.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`, `subprocess`, `re`

### 3.1 Required Directory Structure
```text
Auto_Debugging_Python_Coder/
├── Auto_Debugging_Python_Coder_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── auto_coder.py
└── tests/
    └── test_auto_coder.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** Autonomous Agent framework.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Auto Debugging Coder`.
  - **Commit 2:** Message: `Implement code generation and subprocess execution`.
  - **Commit 3:** Message: `Add self-correction loop based on stderr feedback`.

## 5. Security & Edge Cases
- **Code Execution Risk:** Running LLM-generated code locally is risky. The project must include a stern White-Hat Educational Disclaimer advising users not to run this with destructive prompts (e.g., "delete all files").
