# We are working with the agents and the concepts of the Agents in the LangChain
# Here we will explore the modern and deprecated version of them.
import wikipedia
from langchain_openai import OpenAI,ChatOpenAI
# Loading Modern Version Packages
from langchain_community.tools import WikipediaQueryRun # For query but not needed now
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_core.tools import tool
from langchain.agents import create_agent
# Loading Old Version Packages
from langchain_community.agent_toolkits.load_tools import load_tools
from langchain_classic.agents import AgentType,initialize_agent    
from dotenv import load_dotenv

from typing import List


load_dotenv()
# Need to set a user agent due to the decline of the request of unknown agent by wikipedia

wikipedia.set_user_agent("LangChainAgentDemo/1.0")

# Using deprecated version
def get_info_wikipedia():
    '''This agent is deprecated version'''
    gpt = OpenAI(model='gpt-4o-mini',temperature=0.5)

    tools = load_tools(['wikipedia','llm-math'],llm=gpt)

    agent = initialize_agent(tools,gpt,agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,verbose=True)

    result = agent.run(
        "What is the biggest spider in the world. and What is its length when multiply it with 2"
        )
    
    print(result)


# Using the new and modern way of doing it
@tool('wikipedia_info')
def get_info(query:str) -> str:
    '''Use this tool for any real-world fact and get that fact from the wikipedia as a source'''
    wiki_api_wrapper = WikipediaAPIWrapper(top_k_results=1)
    return wiki_api_wrapper.run(query)

@tool('calculator')
def calculator(expression:str)->str:
    """Use this tool when you need to calculate something. Input should be mathematical expression like 2 + 4.5"""
    try:
        return str(eval(expression,{"__builtin__":None},{}))
    except Exception as e:
        return f"Error while evaluating the math: {str(e)}"
    
def get_info_wikipedia_modern(message:List):
    gpt = ChatOpenAI(model='gpt-4o-mini',temperature=0.5)
    tools = [get_info,calculator]
    agent = create_agent(model=gpt,tools=tools)
    input = {"messages":message}
    result = agent.invoke(input)
    print(result['messages'][-1].content)

if __name__ == "__main__":
    user_message = input("Enter your message: (for exit just type exit) ")
    while user_message != "exit":
        get_info_wikipedia_modern([("user",user_message)])
        user_message = input("\nEnter your message: (for exit just type exit) ")