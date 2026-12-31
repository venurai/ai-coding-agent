
from langgraph.graph import END, START, StateGraph

from src.agent.nodes.planner_node import planner_node
from src.agent.nodes.planner_validation_node import planner_validation_node
from src.agent.nodes.architect_node import architect_node
from src.agent.nodes.architecture_validation_node import (
    architecture_validation_node,
)
from src.agent.nodes.code_generator_node import code_generator_node
from src.agent.nodes.code_generation_validation_node import (
    code_generation_validation_node,
)
from src.agent.nodes.file_writer_node import file_writer_node

from src.agent.routers.planner_router import route_after_validation
from src.agent.routers.architecture_router import (
    route_after_architecture_validation,
)
from src.agent.routers.code_generator_router import (
    route_after_code_generation_validation,
)

from src.agent.state import CodingAgentState

from src.agent.nodes.project_destination_node import (
    project_destination_node,
)

from src.agent.routers.project_destination_router import (
    route_after_project_destination,
)


def build_planner_graph():
    builder = StateGraph(CodingAgentState)

    # --------------------------------
    # Register workflow nodes
    # --------------------------------

    builder.add_node("planner", planner_node)
    builder.add_node("planner_validation", planner_validation_node)
    builder.add_node("architect", architect_node)

    builder.add_node(
        "architecture_validation",
        architecture_validation_node,
    )

    builder.add_node("code_generator", code_generator_node)

    builder.add_node(
        "code_generation_validation",
        code_generation_validation_node,
    )

    builder.add_node("file_writer", file_writer_node)

    builder.add_node(
    "project_destination",
    project_destination_node,
)

    # --------------------------------
    # Initial workflow
    # --------------------------------

    builder.add_edge(START, "planner")

    # --------------------------------
    # Planner execution and validation
    # --------------------------------

    builder.add_edge("planner", "planner_validation")

    builder.add_conditional_edges(
        "planner_validation",
        route_after_validation,
        {
            "approved": "architect",
            "rejected": END,
        },
    )

    # --------------------------------
    # Architect execution and validation
    # --------------------------------

    builder.add_edge("architect", "architecture_validation")

    builder.add_conditional_edges(
        "architecture_validation",
        route_after_architecture_validation,
        {
            "approved": "code_generator",
            "rejected": END,
        },
    )

    # --------------------------------
    # Code generation and validation
    # --------------------------------

    builder.add_edge(
        "code_generator",
        "code_generation_validation",
    )

    builder.add_conditional_edges(
    "code_generation_validation",
    route_after_code_generation_validation,
    {
        "approved": "project_destination",
        "rejected": END,
    },
)

    builder.add_conditional_edges(
    "project_destination",
    route_after_project_destination,
    {
        "approved": "file_writer",
        "rejected": END,
    },
)

    # --------------------------------
    # File writing
    # --------------------------------

    builder.add_edge("file_writer", END)

    return builder.compile()
