import sys

from openai import OpenAI

# Connect to local AI through LM Studio
client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="not-needed",  # LM Studio does not ask for API key
)

SYSTEM_PROMPT = """You are a software test engineer working in a safety-critical
environment (aviation/automotive). Your task is to analyze C code and generate
unit test suggestions.

For each function you analyze:
1. Briefly describe what the function does
2. Identify edge cases and potential failure points
3. Generate concrete unit test cases in C (using simple assert statements)
4. Flag any safety concerns in the implementation

Keep your analysis focused and practical."""


def analyze_code(filepath):
    """Reads a C file and sends it to the local LLM for analysis."""
    with open(filepath, "r") as f:
        code = f.read()

    print(f"\n{'=' * 60}")
    print(f"Analyzing: {filepath}")
    print(f"{'=' * 60}\n")

    response = client.chat.completions.create(
        model="local-model",  # LM Studio ignoriert den Modellnamen
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": f"Analyze this C code and generate unit tests:\n\n```c\n{code}\n```",
            },
        ],
        temperature=0.3,  # niedrig = konsistentere Ergebnisse
    )

    result = response.choices[0].message.content
    print(result)
    save_results(filepath, result)
    return result


def save_results(filepath, analysis_text):
    output_path = filepath.replace(".c", "_analysis.md")
    with open(output_path, "w") as f:
        f.write(f"# Analysis: {filepath}\n\n")
        f.write(analysis_text)
    print(f"\nResults saved to {output_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_c_file>")
        print("Example: python main.py examples/simple_math.c")
        sys.exit(1)

    analyze_code(sys.argv[1])
