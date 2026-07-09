# Here I will create an agent which summrise the video and answer to the questions for that video.
# A simple trick to use the pytubefix instrad of pytube package

import sys 
import pytubefix

sys.modules['pytube'] = pytubefix
sys.modules['pytube.innertube'] = pytubefix.innertube
sys.modules['pytube.request'] = pytubefix.request

from  typing import List
from langchain_openai import ChatOpenAI,OpenAI
from langchain_core.tools import tool
from langchain.agents import create_agent
from langchain_community.document_loaders import YoutubeLoader,assemblyai
from dotenv import load_dotenv

load_dotenv()


@tool
def youtube_downloader(url:str)->str:
    '''Use this tool as the input is the url of the youtube video to get the full information of it using this tool'''
    ytd = YoutubeLoader.from_youtube_url(url,add_video_info=True)
    data = ytd.load()
    return data[0].page_content

def get_youtube_summrise(url:str):
    '''This function will get the result of the youtube video by its url and then gave us a summary of it'''
    gpt = ChatOpenAI(model='gpt-4o-mini',temperature=0.5)
    tools = [youtube_downloader]
    agent = create_agent(model=gpt,tools=tools)
    input = {"messages":[("user",f"Summarise this youtube video with this url using the tool named youtube_downloader for this purpose: {url}")]}
    result = agent.invoke(input)
    print(type(i) for i in result['messages'])
    return result


if __name__ == "__main__":
    user_input = input("Enter the URL: ")
    while user_input != "exit":
        response = get_youtube_summrise(user_input)
        print(len(response['messages']))
        user_input = input("\n Enter the URL: ")
        