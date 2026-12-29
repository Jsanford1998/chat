from app.database.connection import get_connection

def get_tools():
    # Retrieve all tools from the database that are enabled.
    query = """
        SELECT
            ID,
            ToolName,
            Description,
            ProcedureSchema,
            ProcedureName
        FROM dbo.MCP_Tool
        WHERE Enabled = 1
    """
    
    with get_connection() as connection:
        # Create a cursor to execute the query
        cursor = connection.cursor()
        # Execute the SQL query to retrieve the tools
        cursor.execute(query)
        
        columns = [
            # Get the name of each column from the cursor description
            column[0]
            for column in cursor.description 
        ]
        # Return a list of dictionaries, where each dictionary represents a tool with its column names as keys and corresponding row values as values.
        return [
            dict(zip(columns, row))
            for row in cursor.fetchall()
        ]

# Retrieve the parameters for a specific tool based on its ToolID.
def get_tool_parameters(tool_id):

    query = """
        SELECT
            ParameterName,
            Description,
            DataType,
            RequiredFlag
        FROM dbo.MCP_ToolParameter
        WHERE ID = ?
        ORDER BY ID
    """

    with get_connection() as connection:
        # Create a cursor to execute the query
        cursor = connection.cursor()
        # Execute the SQL query to retrieve the parameters for the specified tool ID
        cursor.execute(query, tool_id)
        # Get the column names from the cursor description to use as keys in the resulting dictionaries
        columns = [
            column[0]
            for column in cursor.description
        ]

        return [
            dict(zip(columns, row))
            for row in cursor.fetchall()
        ]