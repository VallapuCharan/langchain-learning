import json

from dotenv import load_dotenv

load_dotenv()

# Changes from old lang chain. (Compare it with langchain_agent branch)
# 1. We do not need the agent exector because it will be abstracted and it will be running on langgraph
# 2. We do not need create react agent instead we import the initialize_agent
# 3. We do not need prompt template because we are not writing custom reach prompt.
# 4. Runnable Lambda is also not needed because we are gonna directly use build in argument.
# 5. Remove structed output and react prompt, we do not need them
# 6. Instead of create reach agent use create agent.

from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch

from schemas import AgentResponse

tools = [TavilySearch()]
llm = ChatOpenAI(model="gpt-4o")


agent = create_agent(
    model=llm,
    tools=tools,
    response_format=AgentResponse,
)


def main():
    result = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "search for 3 job postings for an ai engineer using langchain in the bay area on linkedin and list their details",
                }
            ]
        }
    )
    # Access structured response from the agent .
    print(result["structured_response"])


if __name__ == "__main__":
    main()
