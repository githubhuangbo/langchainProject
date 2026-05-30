# pip install -qU langchain "langchain[anthropic]"
# import os
# os.environ["ANTHROPIC_API_KEY"] = "cr_df4a6aa07f39c51d2f585b9711d16ca386250b5cf683fcbe3a0c68b7f0c89e25"

from langchain.agents import create_agent

def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"

agent = create_agent(
    model="claude-sonnet-4-6",
    tools=[get_weather],
    system_prompt="You are a helpful assistant",
)

result = agent.invoke(
    {"messages": [{"role": "user", "content": "What's the weather in San Francisco?"}]}
)
print(result["messages"][-1].content_blocks)