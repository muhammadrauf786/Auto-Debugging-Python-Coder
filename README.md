# Auto Debugging Python Coder (Self-Correction Agent)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This autonomous agent attempts to fulfill a coding request by writing a Python script, executing it locally, and checking for errors. If the script crashes, the agent feeds the `stderr` stack trace back into the LLM, prompting it to debug and fix its own code. This loop continues until the script runs successfully or reaches the maximum retry limit.

## Features
- **Code Generation:** Prompts OpenAI to generate raw Python code based on user goals.
- **Subprocess Execution:** Safely executes the generated code to verify correctness.
- **Auto-Debugging:** Implements a self-correction feedback loop using standard error output.

## Security Warning & Disclaimer
**White-Hat Educational Tool Only:** This tool executes LLM-generated code locally on your machine. **DO NOT** use destructive prompts (e.g., "delete all files in the directory") as the agent *will* attempt to execute them. Run this in a safe, isolated environment (like a Docker container or VM).

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the agent with a coding prompt:
```bash
python src/auto_coder.py --prompt "Write a script to calculate the first 20 Fibonacci numbers and print them."
```
