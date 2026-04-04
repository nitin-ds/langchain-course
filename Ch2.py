import os
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage
from langchain_openai import AzureChatOpenAI
from langchain_tavily import TavilySearch


load_dotenv()

def search(query: str) -> str:
    """
    Tools that search over the internet.
    Args:
        query : the query to search for
    Results:
        The search result
    """
    print(f"Searching for {query}")
    return "tokyo weather is sunny"

llm = AzureChatOpenAI(  azure_deployment="gpt-4o",
    api_version="2024-12-01-preview",
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    azure_endpoint="https://ai-services-scai-dev-eus2-support-01.cognitiveservices.azure.com/")
tools = {search}
agent = create_agent(model=llm, tools = tools)

def main():
    print('Hello, we are testing langchain agent')
    result = agent.invoke({"messages": HumanMessage(content= "What is the weather of Tokyo")})
    print(result)

if __name__ == "__main__":
    main()
