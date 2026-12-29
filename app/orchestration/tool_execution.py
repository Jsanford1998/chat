from app.database.connection import get_connection
from app.metadata.tool_repository import get_tools, get_tool_parameters

def execute_tool(tool_name,parameters):
    # Retrieve the tool's metadata from the database based on the provided tool name.
    query = """
        SELECT
            ToolID,
            ToolName,
            Description,
            ProcedureSchema,
            ProcedureName
        FROM dbo.mcp_Tool
        WHERE ToolName = ?
    """

    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(query, tool_name)
        tool_metadata = cursor.fetchone()

        if not tool_metadata:
            raise ValueError(f"Tool '{tool_name}' not found in the repository.")

        # Extract the schema and procedure name from the retrieved metadata.
        procedure_schema = tool_metadata.ProcedureSchema
        procedure_name = tool_metadata.ProcedureName

        # Construct the SQL command to execute the stored procedure with parameters.
        sql_command = f"EXEC {procedure_schema}.{procedure_name} "

        # Append parameters to the SQL command.
        param_placeholders = []
        param_values = []
        for param in parameters:
            param_placeholders.append(f"@{param['ParameterName']}=?")
            param_values.append(param['Value'])

        sql_command += ", ".join(param_placeholders)

        # Execute the stored procedure with the provided parameters.
        cursor.execute(sql_command, param_values)