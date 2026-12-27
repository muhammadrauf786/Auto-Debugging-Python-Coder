# Auto Debugging Python Coder: Self-Correcting Code Agent

A small Python experiment in self correction. It asks a model to write a Python script for your goal, runs it in a subprocess, and if it crashes, feeds the traceback back and asks for a corrected version, up to a retry limit.

Full write-up: https://muhammadrauf.com/self-correcting-code-agent-python-auto-debugging/

## Scope and safety, read first

Generated code runs with your full user permissions, filesystem, network and environment. There is no sandbox and no approval step, only a ten second timeout. A generated style script writing a proof file to disk was verified in the 2026-12-27 check. Run this only in a container, VM, or throwaway folder with harmless goals. Success means only exit code zero: wrong output, empty code, an API error converted to a comment, and a missing model package all ended in the success banner in probes. The model never sees its previous code, only the traceback and the goal, so it regenerates blind and each attempt overwrites the same output file, including any file you already had there. Retries three means four attempts; when all crash, the loop ends in silence with exit zero and the abort message in the code never prints. Retries minus one runs nothing, exit zero. Empty prompt accepted. Capitalised code fences and prose before code cost attempts. Live model behaviour was not verified in the check because the package was unavailable; fake replies verified the loop.

## Features

- Generate, run, traceback, retry loop in one readable file
- Required prompt flag, retry count and output filename options
- Ten second subprocess timeout, timeout fed back as error
- Fence stripping for lowercase python and bare fences

## Installation

```bash
git clone https://github.com/muhammadrauf786/Auto-Debugging-Python-Coder.git
cd Auto-Debugging-Python-Coder
pip install -r requirements.txt
python src/auto_coder.py --prompt "Write a script to calculate the first 20 Fibonacci numbers and print them."
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer. Isolated environment strongly recommended.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test exists and passed in the 2026-12-27 check. It only checks that two functions exist. Probes that day verified: crash then fix repaired on attempt two, crash forever gave four attempts then silent exit zero, wrong output and empty code and API exception and missing package all success banner, capitalised fence name error, prose syntax error fed back, timeout fed back, retries minus one nothing, existing output file silently overwritten, generated style script writing a proof file.

## Limitations

- No sandbox or approval: generated code has full user permissions
- Success is exit zero only, no correctness gate against the goal
- Model never sees previous code or stdout, regenerates blind
- Total failure ends silently, exit zero, abort message unreachable
- Setup and API failures converted into runnable success scripts
- Output file overwritten without warning, attempts not kept
- Hardcoded dated model, eight hundred token cap, unpinned dependency
- One existence test only, no loop behaviour tests

## Contributing

See CONTRIBUTING.md. Safety and correctness gate changes come before features.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
