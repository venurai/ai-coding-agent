from pydantic import BaseModel, Field


class ArchitectureComponent(BaseModel):
    name: str = Field(
        min_length=1,
        description="Name of the application component.",
    )

    package_name: str = Field(
        min_length=1,
        description="Java package containing this component.",
    )

    responsibility: str = Field(
        min_length=1,
        description="Primary responsibility of the component.",
    )


class ApiEndpoint(BaseModel):
    method: str = Field(
        min_length=1,
        description="HTTP method such as GET, POST, PUT, DELETE.",
    )

    path: str = Field(
        min_length=1,
        description="REST API endpoint path.",
    )

    description: str = Field(
        min_length=1,
        description="Purpose of the API endpoint.",
    )

    request_model: str | None = Field(
        default=None,
        description="Request DTO name, if applicable.",
    )

    response_model: str = Field(
        min_length=1,
        description="Response DTO or response type.",
    )


class DataModel(BaseModel):
    name: str = Field(
        min_length=1,
        description="Name of the entity or data model.",
    )

    fields: list[str] = Field(
        min_length=1,
        description="Fields belonging to the data model.",
    )

    relationships: list[str] = Field(
        default_factory=list,
        description="Relationships with other data models.",
    )


class ArchitectureOutput(BaseModel):
    architecture_style: str = Field(
        min_length=1,
        description="Architecture pattern, for example layered architecture.",
    )

    architecture_overview: str = Field(
        min_length=1,
        description="High-level explanation of the technical architecture.",
    )

    components: list[ArchitectureComponent] = Field(
        min_length=1,
        description="Application components and responsibilities.",
    )

    package_structure: list[str] = Field(
        min_length=1,
        description="Recommended Java package structure.",
    )

    api_design: list[ApiEndpoint] = Field(
        default_factory=list,
        description="REST API endpoint definitions.",
    )

    data_models: list[DataModel] = Field(
        default_factory=list,
        description="Application entities and data models.",
    )

    dependencies: list[str] = Field(
        default_factory=list,
        description="Required project dependencies.",
    )

    security_design: list[str] = Field(
        default_factory=list,
        description="Security architecture and considerations.",
    )

    exception_handling: list[str] = Field(
        default_factory=list,
        description="Exception handling approach.",
    )

    testing_strategy: list[str] = Field(
        default_factory=list,
        description="Unit, integration, and other testing approaches.",
    )

    design_decisions: list[str] = Field(
        default_factory=list,
        description="Important technical decisions and their rationale.",
    )