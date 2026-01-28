# # # from dotenv import load_dotenv
# # # from langchain_core.prompts import PromptTemplate
# # # from langchain_openai import ChatOpenAI

# # # load_dotenv()


# # # print("hi")

# # # def main ():
# # #     print("Hello from Langchain Course!")
          
# # # if __name__ == "__main__":
# # #     main()
# from dotenv import load_dotenv
# from langchain_core.prompts import PromptTemplate
# from langchain_openai import ChatOpenAI
# from langchain_ollama import ChatOllama
# from langchain_google_genai import GoogleGenerativeAI
# import os 
# load_dotenv()
# api_key=os.getenv("API_KEY")


# def main():
#     print("Hello from langchain-course!")
#     information = """
#     Elon Reeve Musk FRS (/ˈiːlɒn/ EE-lon; born June 28, 1971) is a businessman, known for his leadership of Tesla, SpaceX, X (formerly Twitter), and the Department of Government Efficiency (DOGE). Musk has been the wealthiest person in the world since 2021; as of May 2025, Forbes estimates his net worth to be US$424.7 billion.

# Born to a wealthy family in Pretoria, South Africa, Musk emigrated in 1989 to Canada. He received bachelor's degrees from the University of Pennsylvania in 1997 before moving to California, United States, to pursue business ventures. In 1995, Musk co-founded the software company Zip2. Following its sale in 1999, he co-founded X.com, an online payment company that later merged to form PayPal, which was acquired by eBay in 2002. That year, Musk also became an American citizen.

# In 2002, Musk founded the space technology company SpaceX, becoming its CEO and chief engineer; the company has since led innovations in reusable rockets and commercial spaceflight. Musk joined the automaker Tesla as an early investor in 2004 and became its CEO and product architect in 2008; it has since become a leader in electric vehicles. In 2015, he co-founded OpenAI to advance artificial intelligence (AI) research but later left; growing discontent with the organization's direction and their leadership in the AI boom in the 2020s led him to establish xAI. In 2022, he acquired the social network Twitter, implementing significant changes and rebranding it as X in 2023. His other businesses include the neurotechnology company Neuralink, which he co-founded in 2016, and the tunneling company the Boring Company, which he founded in 2017.

# Musk was the largest donor in the 2024 U.S. presidential election, and is a supporter of global far-right figures, causes, and political parties. In early 2025, he served as senior advisor to United States president Donald Trump and as the de facto head of DOGE. After a public feud with Trump, Musk left the Trump administration and announced he was creating his own political party, the America Party.

# Musk's political activities, views, and statements have made him a polarizing figure, especially following the COVID-19 pandemic. He has been criticized for making unscientific and misleading statements, including COVID-19 misinformation and promoting conspiracy theories, and affirming antisemitic, racist, and transphobic comments. His acquisition of Twitter was controversial due to a subsequent increase in hate speech and the spread of misinformation on the service. His role in the second Trump administration attracted public backlash, particularly in response to DOGE.
#     """

#     summary_template = """
#     given the information {information} about a person I want you to create:
#     1. A short summary
#     2. two interesting facts about them
#     """

#     summary_prompt_template = PromptTemplate(
#         input_variables=["information"], template=summary_template
#     )

#     # llm = ChatOllama(temperature=0, model="gemma3:270m")
#     llm = ChatOpenAI(temperature=1, model="gpt-4o-mini")
#     # llm = ChatOpenAI(temperature=0, model="gpt-3.5-turbo")
#     # llm = GoogleGenerativeAI(temperature=0,model="gemini-2.5-flash")

#     chain = summary_prompt_template | llm

#     response = chain.invoke(input={"information": information})
#     print(response.content)
#     # print(response)

# if __name__ == "__main__":
#     main()



# from dotenv import load_dotenv
# from typing import List
# from pydantic import BaseModel,Field
# from langchain.agents import create_agent ,AgentExecutor 
# from langchain.tools import tool
# from langchain_core.messages import HumanMessage
# from langchain_openai import ChatOpenAI
# from langchain_google_genai import GoogleGenerativeAI
# # from tavily import TavilyClient
# from langchain_tavily import TavilySearch
# import json

# load_dotenv()   
# # tavily = TavilyClient()




# #--------------pydantic schemas for structured response from agent-----------------
# class source(BaseModel):
#     """schema for the source used by agent """

#     url:str = Field(description="url of the source")
# class AgentResponse(BaseModel):
#     '''schema for agent response'''

#     answer:str= Field(description="agents answer to the query")
#     sources:List[source]= Field(description="list of sources used by the agent to generate the answer")

# #------------------------------------------------------------------------------------------ 

# # adding this converts the python function to a langchain tool .Below is the example of a custom tool

# # @tool
# # def search(query: str) -> str:
# #     """
# #     Tool that searches over internet
# #     Args:
# #         query: The query to search for
# #     Returns:
# #         The search result
# #     """
# #     print(f"Searching for {query}")
# #     # return "Noida's weather is cold"
# #     return tavily.search(query=query)
# #----------LLM----  
# llm = ChatOpenAI(model="gpt-4o-mini")

# #-------tools -----------
# tools = [TavilySearch()]


# #-------------------------agent creation ------------------------
# agent = create_agent(model=llm,tools=tools,response_format=AgentResponse)

# agent_executor = AgentExecutor(
#     agent=agent,
#     tools=tools,
#     verbose=True
# )



# def main ():
#     print("Hello from Langchain Course!")
#     result = agent_executor.invoke({
#         "input": "What are the 3 best rated movies?"
#     })

#     # Agent output is a STRING (JSON)
#     raw_output = result["output"]

#     # ✅ Convert JSON string → Pydantic model
#     response: AgentResponse = AgentResponse.model_validate(
#         json.loads(raw_output)
#     )

#     print(response.answer)
#     print(response.sources)

# if __name__ == "__main__":
#     main()


from dotenv import load_dotenv

load_dotenv()
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from tavily import TavilyClient

tavily = TavilyClient()

@tool
def search(query: str) -> str:
    """
    Tool that searches over internet
    Args:
        query: The query to search for
    Returns:
        The search result
    """
    print(f"Searching for {query}")
    return tavily.search(query=query)


llm = ChatOpenAI(model="gpt-4o-mini")
tools = [search]
agent = create_agent(model=llm,tools=tools)


def main():
    print("Hello Ambika from langchain-course!")
    result = agent.invoke({"messages":HumanMessage(content="search for 3 job postings for an ai engineer using langchain in Noida ")})
    print(result)

if __name__ == "__main__":
    main()