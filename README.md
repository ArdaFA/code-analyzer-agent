# Code Analyzer Agent

A Python-based KI agent that analyzes C code and generates 
unit test suggestions using a local LLM.

Designed for safety-critical environments (aviation, automotive) 
where source code must not leave the local machine.

## How it works

1. You provide a C source file
2. Agent 1 (Code Analyzer) identifies functionality, edge cases, 
   and safety concerns
3. Agent 2 (Test Generator) produces unit test suggestions based 
   on the analysis

## Run locally

Requires LM Studio with a loaded model (I have used Qwen2.5 Coder 7B on a Macbook Air m2 16GB RAM).

```bash
pip install -r requirements.txt
python main.py examples/simple_math.c
python main.py examples/sensor_check.c
python agents.py examples/sensor_check.c
```

## Why local?

In safety-critical domains, proprietary source code must stay 
on-premise. This tool uses LM Studio to run inference locally, 
ensuring no code is sent to external APIs.

## Built with

Python, LM Studio, CrewAI
# code-analyzer-agent
