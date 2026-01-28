# from dotenv import load_dotenv
# load_dotenv()   
# from langchain_anthropic import ChatAnthropic
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.tools import Tool
# from langchain.agents import AgentExecutor
# # from langchain.agents.tool_calling import create_tool_calling_agent
# from langchain_openai import ChatOpenAI
# from langchain_tavily import TavilySearch   
# from langchain_community.tools.tavily_search import TavilySearchResults
# from langchain.tools import tool
# from langchain.agents import AgentExecutor, create_openai_tools_agent



# @tool
# def multiply(x: float, y: float) -> float:
#     """Multiply 'x' times 'y'."""
#     return x * y


# if __name__ == "__main__":
#     print("Hello Ambika you are learning Tool Calling")

#     prompt = ChatPromptTemplate.from_messages(
#         [
#             ("system", "you're a helpful assistant"),
#             ("human", "{input}"),
#             ("placeholder", "{agent_scratchpad}"),
#         ]
#     )

#     tools = [TavilySearchResults(), multiply]
#     llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
#     # llm = ChatAnthropic(model="claude-3-sonnet-20240229", temperature=0)

#     agent = create_tool_calling_agent(llm, tools, prompt)
#     agent_executor = AgentExecutor(agent=agent, tools=tools)

#     res = agent_executor.invoke(
#         {
#             "input": "what is the weather in Delhi right now? compare it with Gwalior, output should in in celsious",
#         }
#     )

#     print(res)


from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.prompts import ChatPromptTemplate
# import aiohttp 

@tool
def multiply(x: float, y: float) -> float:
    """Multiply x and y."""
    return x * y


if __name__ == "__main__":
    print("Hello Ambika 👋 You are learning Tool Calling")

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a helpful assistant"),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ]
    )

    tools = [
        TavilySearchResults(),
        multiply
    ]

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0
    )

    agent = create_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )

    agent_executor = agent.invoke(
        agent=agent,
        tools=tools,
        verbose=True
    )

    response = agent_executor.invoke(
        {
            "input": (
                "What is the weather in Delhi right now and compare it with Gwalior. "
                "Output should be in Celsius."
            )
        }
    )

    print("\nFinal Response:\n", response["output"])
