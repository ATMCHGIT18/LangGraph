# Here we explore the first code of the langchain which contains the connection between the code
# and the API using API key and have a simple code which is just a name suggestion of the pet name
# using OpenAI class (object)
from langchain_openai import OpenAI
from dotenv import load_dotenv


load_dotenv()

def generate_names():
    gpt = OpenAI(model='gpt-4o-mini',temperature=0.7)
    result = gpt.invoke("I have a dog name and I want a cool name for it.suggest me only 5 cool names for my dog")
    return result

if __name__ == "__main__":
    print(generate_names())