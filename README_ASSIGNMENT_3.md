# Assignment 3

## How to run

```bash
cd ASSIGNMENT_3
python main.py
```

## Reflections

The model that was used was `qwen2.5-coder:7b` which is a version of qwen as
a more fine tuned model for coding tasks. But it clearly did not live up to it's name that well. This script takes the reports in /reports and uses
`LLMcalls.py` functionality to ask if the report can classify in any of the three
categories. A summary is provided inside of `summary.csv`
