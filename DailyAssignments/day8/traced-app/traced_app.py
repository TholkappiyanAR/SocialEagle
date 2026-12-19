
from langchain_openai import ChatOpenAI

# Initialize the LangChain model
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# Three different prompts
prompts = [
    "What is Python? Explain in exactly 2 sentences.",

    "Explain the difference between Artificial Intelligence "
    "and Machine Learning in 5 bullet points.",

    """You are a Python programming teacher.

    Explain how a Python program works from beginning to end.

    Include:
    1. What Python is
    2. What a variable is
    3. What a function is
    4. What a loop is
    5. A simple Python code example
    6. Explain the code line by line
    7. Give three practical applications of Python

    Make the explanation beginner-friendly and detailed.
    """
]

# Send all three prompts to the model
for i, prompt in enumerate(prompts, start=1):
    print("\n" + "=" * 60)
    print(f"RUN {i}")
    print("=" * 60)

    response = llm.invoke(prompt)

    print("\nPROMPT:")
    print(prompt)

    print("\nANSWER:")
    print(response.content)

print("\nAll three prompts have been processed successfully!")
