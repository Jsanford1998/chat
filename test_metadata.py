# This is a test script to verify the functionality of the tool repository metadata retrieval.
from app.metadata.tool_repository import (
    get_tools,
    get_tool_parameters
)

# Retrieve all tools from the repository
tools = get_tools()
# Iterate through each tool and print its details along with its parameters
for tool in tools:
    # Print the tool's name and description
    print(f"\nTool: {tool['ToolName']}")
    print(f"Description: {tool['Description']}")
    # Retrieve the parameters for the current tool using its ID
    parameters = get_tool_parameters(
        tool["ID"]
    )

    for parameter in parameters:

        print(
            f"  Parameter: {parameter['ParameterName']}"
        )