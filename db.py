import sqlite3
from pprint import pprint

import requests
from langchain_community.utilities.sql_database import SQLDatabase
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
import os

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model




def get_engine_for_chinook_db():
    """Pull sql file, populate in-memory database, and create engine."""
    url = "https://raw.githubusercontent.com/lerocha/chinook-database/master/ChinookDatabase/DataSources/Chinook_Sqlite.sql"
    response = requests.get(url)
    sql_script = response.text

    connection = sqlite3.connect(":memory:", check_same_thread=False)
    connection.executescript(sql_script)
    return create_engine(
        "sqlite://",
        creator=lambda: connection,
        poolclass=StaticPool,
        connect_args={"check_same_thread": False},
    )


engine = get_engine_for_chinook_db()

db = SQLDatabase(engine)

model = init_chat_model(
    model="doubao-seed-1-6-flash-250828",
    model_provider="openai",
    api_key=os.environ.get("API_KEY"),
    base_url="https://ark.cn-beijing.volces.com/api/v3"
)

toolkit = SQLDatabaseToolkit(db=db, llm=model)

pprint(toolkit.get_tools())


from langchain_classic import hub

prompt_template = """

"""

# assert len(prompt_template.messages) == 1
# print(prompt_template.input_variables)

# system_message = prompt_template.format(dialect="SQLite", top_k=5)

agent = create_agent(
    model,
    toolkit.get_tools(),
    # system_prompt=system_message,
)

example_query = "哪个城市的消费者花费最高?"

result = agent.invoke({"messages": [("user", example_query)]})
print(result)


# events = agent.stream(
#     {"messages": [("user", example_query)]},
#     stream_mode="values",
# )
# for event in events:
#     event["messages"][-1].pretty_print()
