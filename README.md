# Code Analyzer Agent

A Python-based AI-agent that analyzes C code and generates 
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
<img width="1217" height="182" alt="image" src="https://github.com/user-attachments/assets/7d46ec03-9abe-4a9f-b4c0-63969e2a52bd" />
<img width="1211" height="357" alt="image" src="https://github.com/user-attachments/assets/3bd0a619-dd76-4a4d-b787-5e893527071b" />
<img width="1213" height="337" alt="image" src="https://github.com/user-attachments/assets/a0e68673-1fb4-41a8-a590-1f9c92df7b76" />
<img width="729" height="802" alt="image" src="https://github.com/user-attachments/assets/64a2d8e6-0f00-4da1-9913-0c653f4035c1" />
<img width="731" height="221" alt="image" src="https://github.com/user-attachments/assets/e69f46aa-9390-43c6-b280-1456c10170a3" />




