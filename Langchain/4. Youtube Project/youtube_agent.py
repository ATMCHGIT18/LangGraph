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

if __name__ == "__main__":
    ytd = YoutubeLoader.from_youtube_url("https://www.youtube.com/watch?v=dQw4w9WgXcQ",
                                         add_video_info=True)    
    data = ytd.load()
    print(data)