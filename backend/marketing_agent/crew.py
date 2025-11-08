from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool


@CrewBase
class MarketingAgent():
    """MarketingAgent crew"""
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    # ---------------- AGENTS ----------------
    @agent
    def saas_analyzer(self) -> Agent:
        return Agent(
            config=self.agents_config['saas_analyzer'],
            tools=[SerperDevTool()],
            verbose=True
        )

    @agent
    def saas_marketing_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['saas_marketing_researcher'],
            tools=[SerperDevTool()],
            verbose=True
        )

    @agent
    def saas_compliance_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['saas_compliance_agent'],
            tools=[SerperDevTool()],
            verbose=True
        )

    @agent
    def saas_execution_planner(self) -> Agent:
        return Agent(
            config=self.agents_config['saas_execution_planner'],
            tools=[SerperDevTool()],
            verbose=True
        )

    # ---------------- TASKS ----------------
    @task
    def step1_collect_saas_info(self) -> Task:
        return Task(
            config=self.tasks_config['step1_collect_saas_info'],
            verbose=True
        )

    @task
    def step2_generate_saas_strategies(self) -> Task:
        return Task(
            config=self.tasks_config['step2_generate_saas_strategies'],
            verbose=True
        )

    @task
    def step3_get_saas_requirements(self) -> Task:
        return Task(
            config=self.tasks_config['step3_get_saas_requirements'],
            verbose=True
        )

    @task
    def step4_create_saas_execution_plan(self) -> Task:
        return Task(
            config=self.tasks_config['step4_create_saas_execution_plan'],
            verbose=True
        )

    # ---------------- CREW ----------------
    @crew
    def crew(self) -> Crew:
        """Creates the MarketingAgent crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
