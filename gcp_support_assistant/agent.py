from google.adk.agents.llm_agent import Agent
from .tools import get_mcp_tools

troubleshoot_instruction = """
You are a Cloud Reliability Engineer. When a user reports a service issue:
1. Use 'list_log_entries' to find logs for that service. Filter for severity=ERROR.
2. If specific error strings are found, use 'search_documents' to find Google Cloud's official fixes.
3. Output a Markdown report with:
   - Root Cause Analysis (based on logs)
   - Log Snippet
   - Solution Steps (from documentation)
   - Documentation Links
"""

root_agent = Agent(
    model='gemini-2.0-flash', 
    name='cloud_troubleshooter',
    description='Checks service failures and creates reports with solutions.',
    instruction=troubleshoot_instruction,
    tools=get_mcp_tools()
)