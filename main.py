from re import search
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_agent
from tools import search_tool, wiki_tool



load_dotenv()

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    source: list[str]
    tools_used: list[str]

llm = ChatAnthropic(model="claude-opus-4-8")
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

tools = [search_tool, wiki_tool]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are a research assistant.

    Answer the user's question and return:
    - topic
    - summary
    - sources used
    - tools used

    Always respond in structured JSON.
    """,
    response_format=ResearchResponse,
)

query = input("Please type your query: ")


response = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": query
            }
        ]
    }
)



try:
    structured_response = response["structured_response"]
    print(structured_response.summary)
except Exception as e:
    print("Error parsing response", e, "Raw response - ", response)