import json 
from tool_functions import search_reddit,get_comments

def execute_tool(tool_name:str, tool_input:dict):
    if tool_name=="search_reddit":
        return json.dumps(search_reddit(**tool_input))
    if tool_name=="get_comments":
        return json.dumps(get_comments(**tool_input))
    else:
        result = {"error": f"Unknown tool: {tool_name}"}  
    return json.dumps(result)          