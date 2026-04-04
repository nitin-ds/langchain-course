import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage
from langchain_openai import AzureChatOpenAI
from langchain_tavily import TavilySearch
# from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

print("TAVILY_API_KEY:", bool(os.getenv("TAVILY_API_KEY")))

# def search(query: str) -> str:
#     """
#     Tools that search over the internet.
#     Args:
#         query : the query to search for
#     Results:
#         The search result
#     """
#     print(f"Searching for {query}")
#     return tavily.search(query=query)

llm = AzureChatOpenAI(  azure_deployment="gpt-4o",
    api_version="2024-12-01-preview",
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_endpoint="https://ai-services-scai-dev-eus2-support-01.cognitiveservices.azure.com/")

# llm = ChatGoogleGenerativeAI(model = "gemini-2.5-flash",
#                         api_key = os.getenv("GEMINI_API_KEY"),
#                          temperature= 0.5,
#                           max_output_tokens=2048 )
tools = [TavilySearch()]
agent = create_agent(model=llm, tools = tools)


def main():
    print('Hello, we are testing langchain agent')
    result = agent.invoke({"messages": HumanMessage(content= "Search top 3 resource to learn prompt engineering")})
    print(result)


if __name__ == "__main__":
    main()
