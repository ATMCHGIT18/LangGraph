# How to use the ChatPromptTemplate and PromptTemplate class
# What is the Chains in the classic version and how to use the chain in the modern version

from langchain_openai import OpenAI
from langchain_core.prompts.prompt import PromptTemplate
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains.llm import LLMChain
from dotenv import load_dotenv


load_dotenv()

def generate_names(pet_type):
    gpt = OpenAI(model='gpt-4o-mini',temperature=0.7)
    # 1. using the PromptTemplate
    # prompt_template = PromptTemplate(
    #     input_variables=['animal_type'],
    #     template="I have a {animal_type} name and I want a cool name for it.suggest me only 5 cool names for my {animal_type}")
    # 2. Using the ChatPromptTemplate
    prompt_template = ChatPromptTemplate(messages=[
        ("human","I have a {animal_type} name and I want a cool name for it.suggest me only 5 cool names for my {animal_type}")
        ])
    # Deprecated version of the Chains
    # chain = LLMChain(llm=gpt,prompt=prompt_template)

    # Modern version of the chains
    chain = prompt_template | gpt
    result = chain.invoke({"animal_type":pet_type})
    return result

if __name__ == "__main__":
    print(generate_names("chicken"))

