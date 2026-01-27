from langchain.agents import create_agent
from langchain_ollama import ChatOllama

llm = ChatOllama(model="ministral-3:14b")

agent = create_agent(
    model=llm,
    tools=[],  # Add tools here if needed
    system_prompt="You are senior software engineer assistant.",
)

result = agent.invoke({
    "messages": [
        {"role": "user", "content": "Explain the concept of dependency injection in software development."}
    ]
})
print(result)