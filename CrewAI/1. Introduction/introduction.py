import os
from crewai import Agent,Process,Crew,Task,LLM
from crewai_tools import SerperDevTool
from dotenv import load_dotenv

load_dotenv()

def serper_result_printer(result) -> None:
    '''This funciton only print the result of the SerperDevTool object.'''
    print("Result: \n\n --------------------------------------------------------")
    for i in result['organic']:
        print("Title: \n",i['title'],"\n")
        print("Link: \n" , i['link'],"\n")
        print("Snippet: \n",i["snippet"],"\n")
        print(15*"=")


if __name__ == "__main__":
    search_tool = SerperDevTool()
    search_query = "Latest News about Football World Cup 2026 USA-Mexico-Canada"
    search_result = search_tool.run(search_query=search_query)

    # Set up our LLM within the CrewAI
    ## It is possible to use other LLM models for this matter
    ### See the documentations of this object too
    llm = LLM(
        model="openai/gpt-4o-mini",
        base_url= "https://api.openai.com/v1",
        temperature=0.5,
        max_tokens=2000,
    )

    # Define Each Agent in the Crew
    scouting_agent = Agent(
        role="Senior Analyst for a Football(Soccer) club",
        goal="Getting data and stats and analyse them for given player or each players in the given team in the World Cup 2026",
        backstory="""You are an expert in finding the data from each player and scout them based
        on their performances and their data only in the World Cup 2026 and enable the club to 
        sign new talents. You understands well each position and you understands the stregnth and 
        weakness of each player and their positions and roles they play.""",
        verbose=True,
        allow_delegaion=False,
        llm=llm,
        tools=[search_tool],
        )
    
    writer_agent = Agent(
        role='Senior Reporter',
        goal="Report a well-structured report for each player based on the research",
        backstory="""You are a skilled writter which you write a well-structured report for
        the managers to read about each player that the researcher or the scouter has been 
        scouted. You just not report the important results found during the research or scouting but
        you add yourself a brief 2 to 4 lines of conclusion for each player.""",
        allow_delegation=True,
        verbose=True,
        llm=llm,
    )

    # Define their Tasks

    scout_task = Task(
        description="Analyse the stats and performance data for {player} or team stats for each player in team that the {player} is plating in WC2026",
        agent=scouting_agent,
        expected_output="A detailed report and analysis on the performance of the {player} and the team that {player} is playing on"
    )

    reporter_task = Task(
        description="report the results of each stats or data after the finding them for the {player} and the national team he is playing in WC2026",
        agent=writer_agent,
        expected_output="Full data and stats for each games {player} played and the national team he is playing with respect to each game he played and at the end conclusion" 
    )

    # Create the CREW

    crew = Crew(
        agents=[scouting_agent,writer_agent],
        tasks=[scout_task,reporter_task],
        verbose=True,
        process=Process.sequential,
    )

    result = crew.kickoff(inputs={"player":"Kai Havertz"})

    print(type(result))

    print(25*"=")
    final_output = result.raw

    print("Final report: \n",25*"-","\n")
    print(final_output)

    print("\n","Task Output: \n",25*"-","\n")
    print(result.tasks_output)

    # Job done! 
    ## Now we have a scouter which can scout each player in WC2026 and send us a really clean report
    ## for us.
