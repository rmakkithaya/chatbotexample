from crewai import Agent, Task, Crew

def run_agent(user_query: str):

    researcher = Agent(
        role="AI Research Chatbot",
        goal="Answer user questions about AI",
        backstory="An expert AI researcher",
        llm="ollama/llama3"
    )

    task = Task(
        description=user_query,
        expected_output="A clear and helpful answer to the user's question",
        agent=researcher
    )

    crew = Crew(
        agents=[researcher],
        tasks=[task]
    )

    return crew.kickoff()
