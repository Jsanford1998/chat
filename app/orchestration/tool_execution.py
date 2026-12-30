from app.database.connection import get_connection
from app.metadata.tool_repository import get_tools, get_tool_parameters

def execute_tool(procedure_name,parameters):

    with get_connection() as connection:
        cursor = connection.cursor()

        # Construct the SQL command to execute the stored procedure with parameters.
        sql_command = f"EXEC [chat].[{procedure_name}] "

        # Append parameters to the SQL command.
        param_placeholders = []
        param_values = []
        for param in parameters:
            param_placeholders.append(f"@{param['ParameterName']}=?")
            param_values.append(param['Value'])

        sql_command += ", ".join(param_placeholders)

        # Execute the stored procedure with the provided parameters.
        print(sql_command)
        #cursor.execute(sql_command, param_values)