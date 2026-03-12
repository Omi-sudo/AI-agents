import os
import google.auth
import google.auth.transport.requests
from google.adk.tools.mcp_tool.mcp_toolset import MCPToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams

def get_mcp_tools():
    credentials, project_id = google.auth.default(
        scopes=["https://www.googleapis.com/auth/cloud-platform"]
    )
    auth_request = google.auth.transport.requests.Request()
    credentials.refresh(auth_request)

    common_headers = {
        "Authorization": f"Bearer {credentials.token}",
        "x-goog-user-project": project_id,
        "x-goog-quota-project": project_id,
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    timeout=30

    logging_tools = MCPToolset(
        connection_params=StreamableHTTPConnectionParams(
            url="https://logging.googleapis.com/mcp",
            headers=common_headers
        )
    )

    # We add a 30-second timeout here to prevent the 'anyio.WouldBlock' hang
    knowledge_tools = MCPToolset(
        connection_params=StreamableHTTPConnectionParams(
            url="https://developerknowledge.googleapis.com/mcp",
            headers=common_headers,
            timeout=30 # Set this explicitly
        )
    )
    timeout=30

    return [logging_tools, knowledge_tools]