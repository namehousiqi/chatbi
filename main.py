import os

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model



messages = [
    (
        "system",
        "你总是能以简洁的语言回答问题",
    ),
    ("human", "中国的首都是"),
]

model = init_chat_model(
    model="doubao-seed-1-6-flash-250828",
    model_provider="openai",
    api_key=os.environ.get("API_KEY"),
    base_url="https://ark.cn-beijing.volces.com/api/v3"
)
agent = create_agent(model)

result = agent.invoke(
    {"messages": messages}
)
print(result)
