import pytest
from pydantic import ValidationError

from src.models.architecture_output import (
    ArchitectureComponent,
    ArchitectureOutput,
    ApiEndpoint,
    DataModel,
)


def test_architecture_component_creation():
    component = ArchitectureComponent(
        name="EmployeeService",
        package_name="com.example.employee.service",
        responsibility="Handles employee business logic.",
    )

    assert component.name == "EmployeeService"
    assert component.package_name == "com.example.employee.service"


def test_api_endpoint_creation():
    endpoint = ApiEndpoint(
        method="POST",
        path="/api/employees",
        description="Creates an employee.",
        request_model="EmployeeRequest",
        response_model="EmployeeResponse",
    )

    assert endpoint.method == "POST"
    assert endpoint.path == "/api/employees"


def test_data_model_creation():
    model = DataModel(
        name="Employee",
        fields=["id: Long", "email: String"],
        relationships=["Many-to-one with Department"],
    )

    assert model.name == "Employee"
    assert len(model.fields) == 2


def test_architecture_output_creation():
    architecture = ArchitectureOutput(
        architecture_style="Layered Architecture",
        architecture_overview="Spring Boot employee management API.",
        components=[
            ArchitectureComponent(
                name="EmployeeService",
                package_name="com.example.employee.service",
                responsibility="Employee business logic.",
            )
        ],
        package_structure=[
            "com.example.employee.controller",
            "com.example.employee.service",
            "com.example.employee.repository",
        ],
        api_design=[
            ApiEndpoint(
                method="GET",
                path="/api/employees",
                description="Returns employees.",
                response_model="List<EmployeeResponse>",
            )
        ],
        data_models=[
            DataModel(
                name="Employee",
                fields=["id: Long", "email: String"],
            )
        ],
        dependencies=["spring-boot-starter-web"],
        security_design=["Validate incoming requests."],
        exception_handling=["Use global exception handling."],
        testing_strategy=["JUnit 5", "Mockito"],
        design_decisions=["Use layered architecture for separation of concerns."],
    )

    assert architecture.architecture_style == "Layered Architecture"
    assert len(architecture.components) == 1
    assert len(architecture.api_design) == 1


def test_architecture_output_rejects_empty_architecture_style():
    with pytest.raises(ValidationError):
        ArchitectureOutput(
            architecture_style="",
            architecture_overview="Example architecture.",
            components=[
                ArchitectureComponent(
                    name="EmployeeService",
                    package_name="com.example.service",
                    responsibility="Business logic.",
                )
            ],
            package_structure=["com.example"],
        )


def test_data_model_requires_at_least_one_field():
    with pytest.raises(ValidationError):
        DataModel(
            name="Employee",
            fields=[],
        )