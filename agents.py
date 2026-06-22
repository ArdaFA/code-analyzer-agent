import os
import sys

from crewai import Agent, Crew, Task
from openai import OpenAI

# LM Studio connection
client = OpenAI(base_url="http://localhost:1234/v1", api_key="not-needed")
os.environ["OPENAI_API_KEY"] = "not-needed"
os.environ["OPENAI_API_BASE"] = "http://localhost:1234/v1"


def call_local_llm(prompt):
    """Helper: lokal LLM send request."""
    response = client.chat.completions.create(
        model="local-model",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )
    return response.choices[0].message.content


# Agent 1: Code Analyzer
code_analyzer = Agent(
    role="Code Analyzer",
    goal="Analyze C code for functionality, edge cases, and safety concerns",
    backstory="You are an experienced software engineer in aviation safety-critical systems. "
    "You review C code and identify what it does, where it could fail, "
    "and what safety risks exist.",
    verbose=True,
)

# Agent 2: Test Generator
test_generator = Agent(
    role="Test Generator",
    goal="Generate comprehensive unit tests based on the code analysis",
    backstory="You are a test engineer specialized in safety-critical software. "
    "Based on a code analysis report, you write concrete unit tests "
    "that cover normal cases, edge cases, and safety-critical scenarios.",
    verbose=True,
)


def run_analysis(code):
    """Run two agents in a row."""

    # Task 1: Analyze the code
    analysis_task = Task(
        description=f"Analyze this C code:\n```c\n{code}\n```\n"
        "Identify: functionality, edge cases, safety concerns.",
        agent=code_analyzer,
        expected_output="A structured analysis report",
    )

    # Task 2: generate a test from task1 report
    test_task = Task(
        description="Based on the code analysis, generate unit tests in C "
        "using assert statements. Cover: normal inputs, boundary values, "
        "invalid inputs, and safety-critical scenarios.",
        agent=test_generator,
        expected_output="C unit test code with comments",
    )

    # Crew: run two agents in a row
    crew = Crew(
        agents=[code_analyzer, test_generator],
        tasks=[analysis_task, test_task],
        verbose=True,
    )

    result = crew.kickoff()
    return result


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python agents.py <path_to_c_file>")
        sys.exit(1)

    with open(sys.argv[1], "r") as f:
        code = f.read()

    result = run_analysis(code)
    print(result)
