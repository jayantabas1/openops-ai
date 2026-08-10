from crewai import Agent, Crew, Process, Task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.project import CrewBase, agent, crew, task, tool
from crewai_tools import DirectoryReadTool, FileReadTool, FileWriterTool


@CrewBase
class BusinessOps:
    """BusinessOps crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    @tool
    def directory_read_tool(self):
        return DirectoryReadTool()

    @tool
    def file_read_tool(self):
        return FileReadTool()

    @tool
    def file_writer_tool(self):
        return FileWriterTool()

    @agent
    def business_operations_manager(self) -> Agent:
        return Agent(
            config=self.agents_config["business_operations_manager"],  # type: ignore[index]
        )

    @agent
    def business_document_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["business_document_analyst"],  # type: ignore[index]
        )

    @agent
    def business_operations_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["business_operations_analyst"],  # type: ignore[index]
        )

    @task
    def identify_and_organize_the_task(self) -> Task:
        return Task(
            config=self.tasks_config["identify_and_organize_the_task"],  # type: ignore[index]
        )

    @task
    def read_the_business_documents_task(self) -> Task:
        return Task(
            config=self.tasks_config["read_the_business_documents_task"],  # type: ignore[index]
        )

    @task
    def analyze_the_information_extracted_task(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_the_information_extracted_task"],  # type: ignore[index]
        )

    @crew
    def crew(self) -> Crew:
        """Creates the BusinessOps crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=False,
            memory=False,
            planning=False,
        )
