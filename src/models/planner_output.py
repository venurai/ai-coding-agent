from pydantic import BaseModel, Field


class ImplementationTask(BaseModel):

    task_id: int = Field(ge=1)

    title: str = Field(min_length=1)

    description: str = Field(min_length=1)

    dependencies: list[int]

    acceptance_criteria: list[str]


class PlannerOutput(BaseModel):

    project_name: str

    project_overview: str

    language: str

    framework: str | None

    build_tool: str | None

    functional_requirements: list[str]

    non_functional_requirements: list[str]

    business_rules: list[str]

    assumptions: list[str]

    open_questions: list[str]

    implementation_plan: list[ImplementationTask]