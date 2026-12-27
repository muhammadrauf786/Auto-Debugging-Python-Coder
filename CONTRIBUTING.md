# Contributing

Thanks for your interest in Auto Debugging Python Coder.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for execution, gate, or feedback changes.
- Generated code must never run without approval or real isolation.
- Success must be checked against the goal, not only exit code.
- Total failure must exit nonzero with a summary.
- Add tests with fake model replies. Never commit API keys.
