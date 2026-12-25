from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

prompt = (
    "Give me exactly 5 healthy breakfast ideas. "
    "Each breakfast should include a source of protein, "
    "whole grains, fruits or vegetables. "
    "Number them from 1 to 5, one idea per line. "
    "Do not include a preamble or any extra explanation."
)

reply = llm.invoke(prompt)

print(reply.content)